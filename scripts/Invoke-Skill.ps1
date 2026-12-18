<#
.SYNOPSIS
PowerShell runner for standalone skill repository str-bootstrapped-profitable-growth.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/str-bootstrapped-profitable-growth'
)

$ErrorActionPreference = 'Stop'
$SkillId = '393'
$SkillSlug = 'str-bootstrapped-profitable-growth'
$RepoUrl = 'https://github.com/vbc-official/str-bootstrapped-profitable-growth.git'

$RequiredInputs = @(
    @{ Field = 'Monthly Net Cash Receipts'; Detail = 'Real cash collected per month after refunds and payment processing fees.' },
    @{ Field = 'Fixed vs Variable Cost Base'; Detail = 'Baseline monthly survival nut (payroll, tools, rent) vs variable delivery costs.' },
    @{ Field = 'Tax & Owner Comp Targets'; Detail = 'Effective corporate/pass-through tax rate and target founder salary/distributions.' },
    @{ Field = 'Cash Reserve Goal'; Detail = 'Target months of operating expenses held in liquid reserve (typically 3-6 months).' }
)
$Checklist = @(
    'Profit-First bank account allocation percentages and bi-weekly transfer schedule',
    'Monthly break-even and survival threshold calculation',
    'Annual prepay and short-payback cash-generation plan',
    'Quarterly tax reserve and owner distribution policy'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Capital-Efficient Bootstrapped Growth and Profit-First Cash Reserves'
            Category = 'Startup, SaaS & Business Finance'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
