# Monthly check that every PlusBook is listed as a Course Resource on floridacourserepo.com
# (portfolio rule, Ron, 2026-12-11). Run by the Task Scheduler task "FCR PlusBook listings (monthly)".
# Read-only: it reports gaps in Tools\logs\plusbook-listings-<date>.txt and changes nothing on the site.
# To fix what it reports: python resources\plusbook_listings.py apply  (from Tools\)
$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot
python resources\plusbook_listings.py check --report
exit $LASTEXITCODE
