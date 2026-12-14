@echo off
setlocal
pushd "%~dp0" || exit /b 1
if exist "YODO_47\Lancer_V47.bat" goto start
if exist "YODO_47" goto error
echo Preparation de YODO Wheels 4.7.6...
powershell.exe -NoProfile -NonInteractive -Command "$ErrorActionPreference='Stop'; $id=[guid]::NewGuid().ToString(); $z=Join-Path $PWD ($id+'.zip'); $d=Join-Path $PWD $id; try { $out=[IO.File]::Open($z,'CreateNew','Write'); try {foreach($i in 0..5){$src=[IO.File]::OpenRead((Join-Path $PWD ('parts/yodo.0'+$i))); try {$src.CopyTo($out)} finally {$src.Dispose()}}} finally {$out.Dispose()}; if ((Get-FileHash -LiteralPath $z -Algorithm SHA256).Hash -ne '966dc1ccd852d81b97918cb93bdbf822273d49cce17402ca04dcae39fa28a66c'){throw 'Archive incomplete'}; Expand-Archive -LiteralPath $z -DestinationPath $d; [IO.Directory]::Move($d,(Join-Path $PWD 'YODO_47')) } finally {if(Test-Path -LiteralPath $z){Remove-Item -LiteralPath $z}}"
if errorlevel 1 goto error
:start
call "YODO_47\Lancer_V47.bat"
popd
exit /b
:error
echo Preparation impossible. Extrayez tout le ZIP dans un nouveau dossier accessible en ecriture.
echo Conservez votre ancien dossier Collections.
pause
popd
exit /b 1
