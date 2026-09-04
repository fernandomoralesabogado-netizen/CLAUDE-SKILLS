# CLAUDE-SKILLS

Colección personal de skills de diseño para Claude Code, Cursor, Codex y otras herramientas de agente. Las skills viven en `.claude/skills/` para que Claude Code las descubra automáticamente en cualquier proyecto donde esté este repositorio.

## Uso en cualquier dispositivo

1. Clona este repositorio.
2. Copia o enlaza la carpeta `.claude/skills/` a la raíz del proyecto donde quieras usarlas, o al directorio global `~/.claude/skills/` para tenerlas disponibles en todos los proyectos.
3. Pídele a Claude que use la skill por su nombre (por ejemplo: "usa la skill impeccable para pulir esta interfaz").

## Skills incluidas

| Skill | Qué hace | Fuente |
|---|---|---|
| `taste-skill` | Frontend anti-slop: infiere la dirección de diseño y entrega interfaces que no parecen plantilla. | Leonxlnx/taste-skill |
| `image-to-code` | Analiza una imagen de referencia y la implementa en código. | Leonxlnx/taste-skill |
| `brandkit` | Genera tableros de identidad de marca. | Leonxlnx/taste-skill |
| `impeccable` | Vocabulario de diseño compartido (polish, audit, critique, animate…) para dirigir la UI con una palabra. | pbakaus/impeccable |
| `ui-ux-pro-max` | Inteligencia de diseño con datos locales: estilos, paletas, tipografías, guías UX, iconos y stacks. | nextlevelbuilder/ui-ux-pro-max-skill |
| `emil-design-eng` | Filosofía de Emil Kowalski sobre pulido de UI, componentes y detalles invisibles. | emilkowalski/skills |
| `vercel-web-design-guidelines` | Audita el código de UI contra las Web Interface Guidelines de Vercel. | vercel-labs/agent-skills |
| `web-design-guidelines` | Guía de diseño web (parte de una colección de 8 skills interconectadas). | lotfb86/web-design-skills |
| `extract-design-system` | Genera design.md, design-guidelines.md y design-components.md desde referencias. | albertzhangz10/design-system-skill |
| `awesome-design` | Catálogo de 68 presets DESIGN.md con el estilo de productos conocidos (Linear, Vercel, Notion…). | VoltAgent/awesome-claude-design |
| `graphify` | Convierte un código base en un grafo de conocimiento consultable. | Graphify-Labs/graphify |

## Notas por skill

- **graphify**: la skill invoca el CLI `graphify`. Para que funcione hay que instalar el paquete en cada dispositivo: `pip install graphifyy` (o `pipx install graphifyy`).
- **ui-ux-pro-max**: incluye un script de búsqueda en Python (`scripts/search.py`) que se ejecuta con la ruta completa de la skill; requiere Python 3.
- **vercel-web-design-guidelines** y **web-design-guidelines**: son dos skills distintas con nombres parecidos. La primera usa las reglas de Vercel; la segunda viene de la colección de lotfb86.
- **awesome-design**: es un catálogo. Los `DESIGN.md` reales están alojados en `getdesign.md` y se descargan bajo demanda (requiere red). El listado completo está en `.claude/skills/awesome-design/reference/catalog.md`.

## Licencias

Cada skill conserva la licencia de su repositorio de origen. Revisa el repo correspondiente antes de redistribuir.
