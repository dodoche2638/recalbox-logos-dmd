"""Pack the YODO Desktop app data in the verified public Windows x64 launcher.

No executable is run. Only the original .bundle data and its required length
and checksum metadata change. Existing Python runtime and launcher stay intact.
"""
from pathlib import Path
import hashlib, json, os, re, struct, sys, tempfile

ROOT=Path(__file__).resolve().parent
TEMPLATE=ROOT/'YODO_Wheels_4.8.8_Public.exe'
TEMPLATE_SHA='bee52a2ab65fee1bd009873863b0bba701ad48508eee67a8f54b7b76c3eae69f'
TARGET=ROOT/'YODO_Wheels_4.9.12_Windows_x64.exe'
AUX='YODO_Identification_496.xz'
APP=('Moteur.py','Bureau.py','Installation.txt')

def require(ok,why):
    if not ok: raise ValueError(why)
def sha(raw):return hashlib.sha256(raw).hexdigest()
def u16(data,p):return struct.unpack_from('<H',data,p)[0]
def u32(data,p):return struct.unpack_from('<I',data,p)[0]
def align(size,boundary):return (size+boundary-1)//boundary*boundary

def checksum(data,offset):
    require(sys.byteorder=='little' and not len(data)%2,'Needs a little-endian build host and aligned file')
    value=sum(memoryview(data).cast('H'))-u16(data,offset)-u16(data,offset+2)
    while value>65535:value=(value&65535)+(value>>16)
    return value+len(data)

def layout(data):
    require(data[:2]==b'MZ','Invalid DOS header')
    pe=u32(data,60);opt=pe+24
    require(data[pe:pe+4]==b'PE\x00\x00' and u16(data,pe+4)==0x8664,'Expected AMD64 PE')
    require(u16(data,pe+6)==5 and u16(data,pe+20)==240 and u16(data,opt)==0x20b,'Unexpected COFF layout')
    require(u16(data,opt+68)==2 and not any(data[opt+144:opt+152]),'Expected original unsigned Windows GUI template')
    section=opt+240
    names=[bytes(data[i:i+8]).rstrip(b'\x00') for i in range(section,section+5*40,40)]
    require(names==[b'.text',b'.data',b'.rdata',b'.idata',b'.bundle'],'Unexpected section order')
    archive=section+4*40
    length,rva,disk,start=struct.unpack_from('<IIII',data,archive+8)
    require(u32(data,archive+36)==0x40000040,'Application data must be read only')
    require(u32(data,opt+32)==4096 and u32(data,opt+36)==512,'Unexpected file or section alignment')
    require(start%512==0 and start+disk==len(data) and align(length,512)==disk,'Inconsistent archive extent')
    require(not any(data[start+length:]),'Unexpected trailing bytes')
    require(u32(data,opt+56)==align(rva+length,4096),'Incorrect image extent')
    require(u32(data,opt+64)==checksum(data,opt+64),'Invalid PE checksum')
    return opt,archive,start,length

def read_entries(data):
    opt,archive,pos,length=layout(data)
    end=pos+length;entries={}
    while pos+4<=end:
        size=u32(data,pos)
        if not size:
            require(pos+4==end,'Incomplete data directory')
            return entries
        require(pos+260+align(size,4)<=end,'Truncated entry')
        name=bytes(data[pos+4:pos+260]).decode('utf-16-le').rstrip('\x00')
        require(name and name not in entries and '\x00' not in name,'Duplicate or empty entry')
        pos+=260
        entries[name]=bytes(data[pos:pos+size])
        require(not any(data[pos+size:pos+align(size,4)]),'Nonzero entry padding')
        pos+=align(size,4)
    raise ValueError('Missing end marker')

def assemble(template,app):
    require(sha(template)==TEMPLATE_SHA,'Unexpected YODO launcher')
    require(set(app)==set(APP)|{AUX} and all(app.values()),'Unexpected application inputs')
    original=read_entries(template)
    require(len(original)==43 and all(n in original for n in ('Moteur.py','Bureau.py','Demarrage.py','runtime\\_lzma.pyd')),'Unexpected runtime')
    expected={**original,**app}
    opt,archive,start,length=layout(template)
    out=bytearray(template[:start])
    for name,payload in expected.items():
        encoded=name.encode('utf-16-le')
        require(len(encoded)<=254,'Name too long')
        out.extend(struct.pack('<I256s',len(payload),encoded))
        out.extend(payload)
        out.extend(bytes(-len(payload)%4))
    out.extend(bytes(4))
    new_length=len(out)-start
    disk=align(new_length,512)
    out.extend(bytes(disk-new_length))
    # File and mapped size of the existing final read-only data section.
    struct.pack_into('<I',out,archive+8,new_length)
    struct.pack_into('<I',out,archive+16,disk)
    struct.pack_into('<I',out,opt+8,u32(template,opt+8)+disk-u32(template,archive+16))
    struct.pack_into('<I',out,opt+56,align(u32(template,archive+12)+new_length,4096))
    struct.pack_into('<I',out,opt+64,checksum(out,opt+64))
    return out,expected

def verify(data,template,expected):
    opt,archive,start,length=layout(template)
    require(layout(data)[:3]==(opt,archive,start),'The original loader layout changed')
    normalized=bytearray(data[:start])
    for field in (archive+8,archive+16,opt+8,opt+56,opt+64):
        normalized[field:field+4]=template[field:field+4]
    require(normalized==template[:start],'Launcher, imports, permissions or loader settings changed')
    require(u32(data,opt+8)-u32(template,opt+8)==len(data)-len(template),'Incorrect initialized data length')
    entries=read_entries(data)
    require(tuple(entries)==tuple(expected) and entries==expected,'Application data did not round-trip')
    require(len(entries)==45,'Unexpected number of bundled entries')
    for name,raw in read_entries(template).items():
        if name not in APP:require(entries[name]==raw,'Changed runtime or launcher dependency')
    return len(entries)


def main():
    import zipfile
    template=TEMPLATE.read_bytes()
    with zipfile.ZipFile(ROOT/'YODO_4.9.12_Desktop_Windows.zip') as archive:
        require(sorted(archive.namelist())==sorted(APP),'Unexpected files')
        resources={name:archive.read(name) for name in APP}
    resources[AUX]=(ROOT/AUX).read_bytes()
    out,expected=assemble(template,resources)
    verify(out,template,expected)
    require(sha(out)=='749cfeee73d2ea38c2ae7c124ca8498297a7614f4eaf5ecfca8c9cc5149cdbdf','Unexpected 4.9.12 Windows image')
    TARGET.write_bytes(out)
    print(TARGET.name,len(out),'bytes','SHA256',sha(out))
if __name__=='__main__':main()
