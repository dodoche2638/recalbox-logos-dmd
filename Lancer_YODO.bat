@echo off
setlocal
pushd "%~dp0" || exit /b 1
if exist "YODO_47\Lancer_V47.bat" goto start
if exist "YODO_47" goto error
echo Preparation de YODO Wheels 4.7...
powershell.exe -NoProfile -NonInteractive -Command "$ErrorActionPreference='Stop'; $id=[guid]::NewGuid().ToString(); $z=Join-Path $PWD ($id+'.zip'); $d=Join-Path $PWD $id; try { $out=[IO.File]::Open($z,'CreateNew','Write'); try {foreach($i in 0..5){$src=[IO.File]::OpenRead((Join-Path $PWD ('parts/yodo.0'+$i))); try {$src.CopyTo($out)} finally {$src.Dispose()}}} finally {$out.Dispose()}; if ((Get-FileHash -LiteralPath $z -Algorithm SHA256).Hash -ne 'd1df75c4c0a70549c354bac7ad6b5b6034c141e086d58bd2bf4f10088b9ad8fe'){throw 'Archive incomplete'}; Expand-Archive -LiteralPath $z -DestinationPath $d; [IO.Directory]::Move($d,(Join-Path $PWD 'YODO_47')) } finally {if(Test-Path -LiteralPath $z){Remove-Item -LiteralPath $z}}"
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
