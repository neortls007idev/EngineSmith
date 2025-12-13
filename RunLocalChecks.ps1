
Write-Host "=========================================="
Write-Host "      ENGINE SMITH LOCAL CHECKS"
Write-Host "=========================================="

# 1. Linting
Write-Host "`n[1/4] Running Pylint..." -ForegroundColor Cyan
try {
    pylint Tools/SmithBuildTool/sbt.py
    if ($LASTEXITCODE -ne 0) { 
        Write-Error "Pylint failed or found issues."
        exit $LASTEXITCODE 
    }
}
catch {
    Write-Warning "Pylint command not found. Ensure it is installed (pip install pylint)."
    # We don't exit here to allow other checks to run if linting isn't set up, 
    # but strict checking would exit. The user wants "ensure they always pass", so we should probably fail.
    # However, if it's missing, maybe we should try installing or just fail.
    # Let's assume strict environment.
    exit 1
}

# 2. Generate Project Files
Write-Host "`n[2/4] Generating Project Files..." -ForegroundColor Cyan
python Tools/SmithBuildTool/sbt.py generate
if ($LASTEXITCODE -ne 0) { 
    Write-Error "SBT Generate failed."
    exit $LASTEXITCODE 
}

# 3. Configure and Build
Write-Host "`n[3/4] Configuring and Building (Debug)..." -ForegroundColor Cyan
cmake -S . -B Build
if ($LASTEXITCODE -ne 0) { 
    Write-Error "CMake Configure failed."
    exit $LASTEXITCODE 
}

cmake --build Build --config Debug | Out-File -FilePath build_out.txt -Encoding UTF8
if ($LASTEXITCODE -ne 0) { 
    Write-Error "CMake Build failed. Last 200 lines of output:"
    Get-Content build_out.txt -Tail 200
    Remove-Item build_out.txt -ErrorAction SilentlyContinue
    exit $LASTEXITCODE 
}
Remove-Item build_out.txt -ErrorAction SilentlyContinue

# 4. Run Tests
Write-Host "`n[4/4] Running Unit Tests..." -ForegroundColor Cyan
$UnitTestsPath = ".\UnitTests.exe"
if (-not (Test-Path $UnitTestsPath)) {
    $UnitTestsPath = ".\Build\Debug\UnitTests.exe"
}
if (-not (Test-Path $UnitTestsPath)) {
    # Check possibly in Build/
    $UnitTestsPath = ".\Build\UnitTests.exe"
}

if (Test-Path $UnitTestsPath) {
    Write-Host "Executing $UnitTestsPath..."
    & $UnitTestsPath
    if ($LASTEXITCODE -ne 0) { 
        Write-Error "Unit Tests failed."
        exit $LASTEXITCODE 
    }
}
else {
    Write-Error "UnitTests.exe not found."
    exit 1
}

# Optional: Run ReflectionTest if it exists (since user was working on it)
$ReflectionTestPath = ".\ReflectionTest.exe"
if (-not (Test-Path $ReflectionTestPath)) {
    $ReflectionTestPath = ".\Build\Debug\ReflectionTest.exe"
}

if (Test-Path $ReflectionTestPath) {
    Write-Host "`n[Bonus] Running Reflection Tests..." -ForegroundColor Cyan
    & $ReflectionTestPath
    if ($LASTEXITCODE -ne 0) { 
        Write-Error "Reflection Tests failed."
        exit $LASTEXITCODE 
    }
}

Write-Host "`n=========================================="
Write-Host "   ✅ ALL CHECKS PASSED ✅"
Write-Host "=========================================="
