# Ejecutar despues de iniciar sesion en GitHub con: gh auth login
# Codigo de un solo uso en: https://github.com/login/device

Set-Location $PSScriptRoot

Write-Host "Creando repositorio y subiendo codigo..." -ForegroundColor Cyan

gh repo create infra-check --public --source=. --remote=origin --push --description "Trabajo final Programacion 1 - Verificador de conectividad TCP (Infraestructura ISTEA)"

if ($LASTEXITCODE -eq 0) {
    Write-Host ""
    Write-Host "Listo: https://github.com/p4b3l1t0/infra-check" -ForegroundColor Green
    Write-Host "Recorda invitar a juampaweb si el repo queda privado." -ForegroundColor Yellow
} else {
    Write-Host ""
    Write-Host "Si el repo ya existe, proba:" -ForegroundColor Yellow
    Write-Host "  git push -u origin main"
}
