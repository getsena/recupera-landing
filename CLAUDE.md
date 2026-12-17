# CLAUDE.md

Guía para Claude Code en este repositorio.

## Qué es recupera-landing

recupera landing

**Repo:** `getsena/recupera-landing`
**Stack:** Next.js / React
**Puerto local:** N/A

## Stack y dependencias

Ver `package.json` / `pyproject.toml` / equivalente para la lista completa.

**Para levantar localmente:**

```bash
# Instalar dependencias
npm install   # o: pip install -r requirements.txt / poetry install

# Levantar servidor de desarrollo
npm run dev   # o el comando equivalente del stack
```

## Convenciones

### Commits

Formato conventional commits:

```
feat(scope): descripción #N
fix(scope): descripción #N
hotfix(scope): descripción #N
refactor(scope): descripción #N
docs(scope): descripción #N
chore(scope): descripción #N
```

Types válidos: `feat`, `fix`, `hotfix`, `refactor`, `docs`, `test`, `chore`, `perf`, `ci`, `build`, `style`, `revert`. Header máximo 100 chars.

### Branching

Modelo **3 branches protegidas**:

| Branch                        | Rol                                                        |
| ----------------------------- | ---------------------------------------------------------- |
| `main`                        | Producción. Solo recibe merges desde `staging` y hotfixes. |
| `staging`                     | Pre-producción / QA. Recibe merges desde `dev`.            |
| `dev`                         | Integración. Default para features y fixes.                |
| `feat/*`, `fix/*`, `hotfix/*` | Ramas de trabajo efímeras.                                 |

**Flujo estándar:**

1. Crea branch desde `dev`: `git checkout -b feat/issue-{N}-descripcion`
2. Commits conventional referenciando issue: `feat(scope): descripción #N`
3. Abre PR contra `dev`. Body incluye `Closes #N`.
4. Squash merge → `dev`.

### Tests

- Cada feature requiere: happy path + validation errors + auth errors.
- No escribir tests vacíos sin asserts.
- Correr el test con el código roto para confirmar que falla primero.

## Context policy

Todo contexto de proyecto vive en GitHub.

| Contexto                | Dónde                                     |
| ----------------------- | ----------------------------------------- |
| Estado de una feature   | Issue de GitHub (comments)                |
| Plan de un work-item    | Body del issue padre + sub-issues (tasks) |
| Progreso de sesión      | Comment en el issue activo                |
| Convenciones            | Este `CLAUDE.md` + `.claude/rules/`       |
| Preferencias personales | `CLAUDE.local.md` (no commitear)          |

## Flujo estándar de trabajo

Las skills y los agentes vienen de los plugins `sena` y `sena-web` (repo privado `getsena/sena-claude`). Se instalan solos al abrir el repo con Claude Code: la primera vez hay que ejecutar `/reload-plugins`. Para cambiarlos, PR a `sena-claude`, no copias aquí.

```
Desarrollo:
  /sena:empezar → /sena:planificar → /sena:construir → /sena:revisar → /sena:cerrar

Soporte:
  /sena:depurar          — cuando algo falla
  /sena:guardar-contexto — cuando aprendiste algo que debe durar
  /sena:nota-brain       — cuando cambia lo que se ve en el sitio
```

No hace falta escribir los comandos: Claude usa cada skill según el pedido, y delega el diseño, las animaciones y el código a los agentes de `sena-web`.

**Reglas operativas para Claude:**

1. Este repo es público: issues, commits y PR sin contexto interno.
2. Antes de un PR: `yarn tsc`, `yarn lint` y `yarn build`.
3. Si cambia lo que se ve en el sitio, una línea en `docs/producto/cambios.md` (ver su README). Al llegar a `dev` se copia sola a `sena-brain`.
4. Aprendizajes que deben persistir: commitear al `CLAUDE.md` o a `.claude/rules/`.
