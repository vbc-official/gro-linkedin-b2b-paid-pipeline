<#
.SYNOPSIS
PowerShell runner for standalone skill repository gro-linkedin-b2b-paid-pipeline.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/gro-linkedin-b2b-paid-pipeline'
)

$ErrorActionPreference = 'Stop'
$SkillId = '331'
$SkillSlug = 'gro-linkedin-b2b-paid-pipeline'
$RepoUrl = 'https://github.com/vbc-official/gro-linkedin-b2b-paid-pipeline.git'

$RequiredInputs = @(
    @{ Field = 'Target Account List (TAL) & ICP'; Detail = 'CSV of target company names/domains, employee headcount ranges, industries, and target job titles/seniorities.' },
    @{ Field = 'CRM Funnel Benchmarks'; Detail = 'Historical Lead-to-MQL, MQL-to-SQL, SQL-to-Closed-Won rates, and average contract value (ACV).' },
    @{ Field = 'Sales Cycle Length'; Detail = 'Median days from first touch to opportunity creation and closed-won deal.' },
    @{ Field = 'Content & Offer Assets'; Detail = 'Case studies, benchmark reports, interactive demos, and high-intent demo/audit offers.' }
)
$Checklist = @(
    'Cleaned ABM audience matrix with match-rate verification and exclusion lists.',
    'Cold + Warm campaign structure with Thought Leader and proof-based creative briefs.',
    'CRM pipeline attribution setup and offline conversion sync spec.',
    'Quarterly Cost-per-SQO and pipeline-influenced ROI dashboard.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Account-Based LinkedIn Ads Targeting and Pipeline Attribution'
            Category = 'Growth, Paid Ads & CRO'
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
