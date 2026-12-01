param([switch]$SkipAlreadyPassedLocaleTest)
$ErrorActionPreference='Stop'
Set-Location (Split-Path $PSScriptRoot -Parent)
$jdk=Get-ChildItem '.local-tools' -Directory | Where-Object {Test-Path (Join-Path $_.FullName 'bin\javac.exe')} | Select-Object -First 1
if(!$jdk){throw 'Portable JDK21 missing'}
$env:JAVA_HOME=$jdk.FullName
$env:Path="$($jdk.FullName)\bin;$env:Path"
$excludes=@('-x',':composeApp:buildWindowsPlayerBridge','-x',':composeApp:prepareWindowsPlayerRuntime','-x',':composeApp:generateWindowsPlayerRuntimeIndex','-x',':composeApp:prepareWindowsPythonLib','-x',':composeApp:generateWindowsPythonLibIndex','-x',':composeApp:buildWindowsQuickJs','-x',':composeApp:buildWindowsNuvioEngine','-x',':composeApp:buildWindowsWhisper','-x',':composeApp:buildWindowsUsenetEngine')
$flags=@('--no-daemon','--no-configuration-cache','--console=plain','-Pkotlin.daemon.jvmargs=-Xmx8192M','-Dorg.gradle.jvmargs=-Xmx4096M')
python scripts/ptbr_validate.py
if($LASTEXITCODE -ne 0){throw 'Resource validation failed'}
python -m unittest discover -s scripts -p test_ptbr_validate.py
if($LASTEXITCODE -ne 0){throw 'Python tests failed'}
python scripts/ptbr_stage_official_native.py
if($LASTEXITCODE -ne 0){throw 'Official native stage failed'}
if(!$SkipAlreadyPassedLocaleTest){
 & .\gradlew.bat :composeApp:desktopTest --tests com.nuvio.app.features.settings.BrazilianPortugueseLocaleTest @flags @excludes *> docs-ptbr/locale-test-staged-native.log
 if($LASTEXITCODE -ne 0){throw 'Locale tests failed; packaging stopped'}
}
$test=Get-Content docs-ptbr/locale-test-staged-native.log -Raw
if($test -notmatch 'BUILD SUCCESSFUL'){throw 'No successful locale test log'}
$testXml='composeApp/build/test-results/desktopTest/TEST-com.nuvio.app.features.settings.BrazilianPortugueseLocaleTest.xml'
if(!(Test-Path $testXml)){throw 'No focused test report'}
[xml]$r=Get-Content $testXml -Raw
if([int]$r.testsuite.tests -ne 3 -or [int]$r.testsuite.failures -ne 0 -or [int]$r.testsuite.errors -ne 0 -or [int]$r.testsuite.skipped -ne 0){throw 'Focused locale test not fully passed'}
'LOCALE_TEST_3_PASS'
& .\gradlew.bat :composeApp:createDistributable @flags @excludes *> docs-ptbr/package-jvm-preview.log
$code=$LASTEXITCODE
Get-Content docs-ptbr/package-jvm-preview.log -Tail 40
if($code -ne 0){throw "JVM package failed: $code"}
$image='composeApp/build/compose/binaries/main/app/Nuvio'
if(!(Test-Path "$image/Nuvio.exe")){throw 'Package executable missing'}
$manifest=Get-Content .local-tools/native-stage-manifest.json -Raw | ConvertFrom-Json
foreach($entry in $manifest.files.PSObject.Properties){
 $p=$entry.Name
 if($p -match '^windows-runtime/(.+)$'){$target=Join-Path $image $Matches[1]}
 elseif($p -match '^windows/(.+)$'){$target=Join-Path $image $Matches[1]}
 elseif($p -match '^windows-pylib/(.+)$'){$target=Join-Path "$image/lib/python3.14" $Matches[1]}
 else{throw "Unknown manifest path $p"}
 if(!(Test-Path $target) -or (Get-FileHash $target -Algorithm SHA256).Hash.ToLowerInvariant() -ne $entry.Value){throw "Packaged native file mismatch: $p"}
}
foreach($name in @('data','data.old','portable','portable.txt')){if(Test-Path "$image/$name"){throw "Unexpected profile or marker in package: $name"}}
'JVM_PACKAGE_NATIVE_HASHES_PASS'
Write-Output "IMAGE=$((Resolve-Path $image).Path)"
