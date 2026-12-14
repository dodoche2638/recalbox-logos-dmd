@echo off
setlocal
pushd "%~dp0" || exit /b 1
set "APP=YODO_Wheels_4.8.8_Public.exe"
echo Verification de YODO Wheels 4.8.8...
powershell.exe -NoProfile -NonInteractive -Command "$ErrorActionPreference='Stop'; $id=[guid]::NewGuid().ToString(); $z=Join-Path $PWD ($id+'.zip'); $d=Join-Path $PWD $id; $app=Join-Path $PWD $env:APP; $hash='bee52a2ab65fee1bd009873863b0bba701ad48508eee67a8f54b7b76c3eae69f'; if(Test-Path -LiteralPath $app){if((Get-FileHash -LiteralPath $app).Hash -ne $hash){throw 'EXE different'}; exit 0}; try { $out=[IO.File]::Open($z,'CreateNew','Write'); try {foreach($i in 0..5){$src=[IO.File]::OpenRead((Join-Path $PWD ('parts/public.0'+$i))); try {$src.CopyTo($out)} finally {$src.Dispose()}}} finally {$out.Dispose()}; if ((Get-FileHash -LiteralPath $z).Hash -ne 'fc2d66c6853b50f71fc79f966d2f4563b4df54da858ee43c555570fc7103fefc'){throw 'Archive incomplete'}; Expand-Archive -LiteralPath $z -DestinationPath $d; $file=Join-Path $d $env:APP; if((Get-FileHash -LiteralPath $file).Hash -ne $hash){throw 'EXE incomplet'}; [IO.File]::Move($file,$app); [IO.Directory]::Delete($d) } finally {if(Test-Path -LiteralPath $z){Remove-Item -LiteralPath $z}}"
if errorlevel 1 goto error
start "" "%APP%"
popd
exit /b
:error
echo Preparation impossible. Extrayez tout le ZIP dans un nouveau dossier accessible en ecriture.
pause
popd
exit /b 1
