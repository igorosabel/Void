# Restricted preview SSH regression; uses locally provisioned keys only.

param(
    [string]$Key = (Join-Path $env:USERPROFILE ".ssh\void-preview-deploy\void-preview-deploy"),
    [string]$KnownHosts = (Join-Path $env:USERPROFILE ".ssh\void-preview-deploy\known_hosts")
)

& {
    $ErrorActionPreference = "Stop"
    $Target = "void-deploy@void.osumi.es"

    if (-not (Test-Path -LiteralPath $Key -PathType Leaf)) {
        throw "Deployment private key not found."
    }

    if (-not (Test-Path -LiteralPath $KnownHosts -PathType Leaf)) {
        throw "Verified known_hosts file not found."
    }

    $SshOptions = @(
        "-F", "none",
        "-p", "22",
        "-i", $Key,
        "-T",
        "-n",
        "-o", "BatchMode=yes",
        "-o", "IdentitiesOnly=yes",
        "-o", "IdentityAgent=none",
        "-o", "StrictHostKeyChecking=yes",
        "-o", "UserKnownHostsFile=$KnownHosts",
        "-o", "GlobalKnownHostsFile=none",
        "-o", "HostKeyAlgorithms=ssh-ed25519",
        "-o", "ConnectTimeout=10"
    )

    $Results = [System.Collections.Generic.List[object]]::new()

    function Test-SshCommand {
        param(
            [string]$Name,
            [string[]]$Arguments,
            [int]$ExpectedCode,
            [string]$ExpectedOutput
        )

        $ErrorActionPreference = "Continue"

        $Output = @(
            & ssh.exe @SshOptions @Arguments 2>&1
        )

        $ExitCode = $LASTEXITCODE

        $OutputText = ($Output | ForEach-Object {
            $_.ToString()
        }) -join [Environment]::NewLine

        $Passed = (
            ($ExitCode -eq $ExpectedCode) -and
            ($OutputText -match $ExpectedOutput)
        )

        Write-Host ""
        Write-Host "========== $Name =========="
        Write-Host $OutputText
        Write-Host "Exit code: $ExitCode"
        Write-Host "Expected:  $ExpectedCode"

        if ($Passed) {
            Write-Host "PASS" -ForegroundColor Green
        }
        else {
            Write-Host "FAIL" -ForegroundColor Red
        }

        $Results.Add([PSCustomObject]@{
            Test = $Name
            ExitCode = $ExitCode
            Expected = $ExpectedCode
            Passed = $Passed
        })
    }

    Test-SshCommand `
        -Name "Authorized probe" `
        -Arguments @($Target, "probe") `
        -ExpectedCode 0 `
        -ExpectedOutput "VOID PREVIEW DEPLOY PROBE OK"

    if (-not $Results[0].Passed) {
        throw "Initial connection failed. Remaining tests cancelled."
    }

    Test-SshCommand `
        -Name "Arbitrary command" `
        -Arguments @($Target, "whoami") `
        -ExpectedCode 126 `
        -ExpectedOutput "Command not permitted"

    Test-SshCommand `
        -Name "Other applications access" `
        -Arguments @($Target, "ls /var/www/vhosts/osumi.es") `
        -ExpectedCode 126 `
        -ExpectedOutput "Command not permitted"

    Test-SshCommand `
        -Name "Command chaining" `
        -Arguments @($Target, "probe; whoami") `
        -ExpectedCode 126 `
        -ExpectedOutput "Command not permitted"

    Test-SshCommand `
        -Name "Shell access" `
        -Arguments @($Target) `
        -ExpectedCode 126 `
        -ExpectedOutput "Command not permitted"

    Test-SshCommand `
        -Name "SFTP subsystem" `
        -Arguments @("-s", $Target, "sftp") `
        -ExpectedCode 126 `
        -ExpectedOutput '^(?:\s*|ERROR: Command not permitted\.\s*)$'

    Test-SshCommand `
        -Name "Remote port forwarding" `
        -Arguments @(
            "-o", "ExitOnForwardFailure=yes",
            "-R", "127.0.0.1:0:127.0.0.1:22",
            $Target, "probe"
        ) `
        -ExpectedCode 255 `
        -ExpectedOutput "remote port forwarding failed"

    Test-SshCommand `
        -Name "Authentication without public key" `
        -Arguments @(
            "-o", "PubkeyAuthentication=no",
            $Target, "probe"
        ) `
        -ExpectedCode 255 `
        -ExpectedOutput "Permission denied"

    $PassedCount = @(
        $Results | Where-Object { $_.Passed }
    ).Count

    $FailedCount = $Results.Count - $PassedCount

    Write-Host ""
    Write-Host "========== SSH VALIDATION SUMMARY =========="
    $Results | Format-Table -AutoSize | Out-Host
    Write-Host "Passed: $PassedCount"
    Write-Host "Failed: $FailedCount"

    if ($FailedCount -ne 0) {
        throw "SSH VALIDATION FAILED"
    }

    Write-Host "SSH VALIDATION PASSED" -ForegroundColor Green
}