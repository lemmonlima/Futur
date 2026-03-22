# 🚀 Configurar Despliegue Automático con Git

## ¿Por qué Git?
- ✅ **Cambios automáticos** - Cada vez que hagas commit, se actualiza la web
- ✅ **Historial de cambios** - Puedes ver qué cambió y cuándo
- ✅ **Trabajo en equipo** - Si trabajas con otros
- ✅ **Backup automático** - Tu código está seguro en la nube

## Pasos para configurar:

### 1. Crear repositorio en GitHub
```bash
# Inicializar Git en tu proyecto
git init
git add .
git commit -m "Primer commit - Plan Futuro"

# Crear repositorio en GitHub.com
# Luego conectar:
git remote add origin https://github.com/TU_USUARIO/plan-futuro.git
git push -u origin main
```

### 2. Conectar Netlify con GitHub
1. En Netlify: **Site settings** → **Build & deploy** → **Deploy contexts**
2. Conectar con GitHub
3. Seleccionar tu repositorio
4. Configurar:
   - **Build command:** (dejar vacío - es solo HTML)
   - **Publish directory:** `/` (raíz del proyecto)

### 3. Flujo de trabajo
```bash
# Cada vez que hagas cambios:
git add .
git commit -m "Descripción de los cambios"
git push origin main

# ¡Automáticamente se actualiza la web!
```

## Ventajas:
- 🔄 **Actualización automática** - Solo hacer commit y push
- 📝 **Historial completo** - Puedes ver todos los cambios
- 🔒 **Backup seguro** - Tu código está en GitHub
- 👥 **Colaboración** - Otros pueden contribuir




Módulos que difieren entre Plan Ångström (Seidel) y Plan Metastasis (Mierke)
Solo en Plan Ångström (Seidel)

12-PHY-MWPTKS1 — Stochastic Processes in Physics, Biology and Earth Sciences · 10 LP (WP1, procesos estocásticos).
12-PHY-BW3MO1 — Introduction to Photonics I · 5 LP (WP1, fotónica / óptica avanzada).
12-PHY-MWPEMSP — Single-Molecule Spectroscopy · 5 LP (WP1, técnicas de molécula única).
Solo en Plan Metastasis (Mierke)

12-PHY-MWPSTP2 — Statistical Mechanics of Deep Learning · 10 LP (WP1, mecánica estadística de ML).


12-PHY-BMWNUM — Numerical Approaches to Theoretical Physics · 5 LP (métodos numéricos avanzados).
11-BIO-126 — Grundlagen der Zellbiologie · 5 LP (biología celular básica).
12-PHY-MWPM1 — Cellular Biophysics 1 · 5 LP (biofísica celular, parte 1).
12-PHY-MWPPOC1 — Physics of Cancer I · 5 LP (física del cáncer, parte 1).
12-PHY-MWPM3 — Cellular Biophysics 2 · 5 LP (biofísica celular, parte 2).
12-PHY-MWPPOC2 — Physics of Cancer II · 5 LP (física del cáncer, parte 2).
12-PHY-BMWMED1 — Introduction to Medical Physics 1 · 5 LP (física médica).


11-BCH-0312 — Grundlagen der Biochemie · 10 LP (WP2 grande de bioquímica).
11-201-5101 — Einführung in die Biochemie · 5 LP (bioquímica introductoria corta).