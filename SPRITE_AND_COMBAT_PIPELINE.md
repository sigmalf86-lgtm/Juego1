# Estándar y Pipeline de Sprites y Animaciones de Combate (Paragonia)

Este documento define la arquitectura y el pipeline técnico estandarizado para la creación, procesamiento y animación de todos los héroes y enemigos de Paragonia. Conserva la fórmula probada y aprobada con el **Guerrero**, el **Bandido de Espadas** y el **Bandido Arquero**.

---

## 1. Especificaciones de Lienzo y Escala de Personajes

Para garantizar armonía visual 1:1 y que ningún personaje flote ni se hunda al cambiar de pose:

* **Dimensiones de Lienzo Estándar**:
  * Ancho base: `280px` (o hasta `320px` para poses con arcos tensados, armas largas o estelas de fuego).
  * Alto base fijo: `320px`.
* **Altura del Personaje**:
  * Personajes humanoides estándar: `~305px` de altura (desde la coronilla/capucha hasta la suela de las botas).
* **Línea de Suelo / Anclaje de Botas**:
  * **y = 312** (8 píxeles de margen transparente en la base del lienzo).
  * Tanto la pose de guardia como la de ataque deben compartir exactamente esta misma línea de suelo.
* **Orientación en el Diorama**:
  * **Héroes (a la izquierda)**: Miran hacia la **DERECHA** (`-->`), encarando al enemigo.
  * **Enemigos (a la derecha)**: Miran hacia la **IZQUIERDA** (`<--`), encarando al héroe. Si la hoja de arte original mira a la derecha, se aplica `-flop` horizontal.

---

## 2. Poses Requeridas por Personaje / Enemigo

1. **Guardia de Batalla (`_guard.png` o `.png` base)**:
   * Postura de reposo tensa y lista para el combate.
   * Arma preparada, mirada al rival.
2. **Ataque Normal (`_attack.png` o `_attack_normal.png`)**:
   * Despliegue del ataque (estocada, corte o tensado y suelta de proyectil).
3. **Ataque Crítico / Especial (`_attack_crit.png`)** *(opcional para jefes o héroes)*:
   * Efectos de impacto aumentado, brillo o movimiento extendido.

---

## 3. Pipeline de Ataques a Distancia y Proyectiles

Para arqueros, magos y monstruos con ataques a distancia:

### A. Proyectil en Vuelo
* El asset del proyectil se orienta hacia el objetivo (flecha apuntando a la izquierda para enemigos, derecha para magos/héroes).
* Trayectoria fluida en la arena con porcentajes (`left: 65%` a `left: 36%` para enemigos; `left: 38%` a `58%` para el héroe).
* **Duración de Vuelo Óptima**: `0.40s - 0.42s` (`ease-in`) para que el ojo humano aprecie con claridad la saeta cruzando el aire.

### B. Efecto de Impacto
* En el milisegundo exacto de llegada (400ms):
  1. El proyectil en vuelo se oculta (`setActiveEnemyArrow(false)`).
  2. Se detona el efecto de impacto agresivo (`setActiveHeroImpact(true)`).
  3. Se activa el sonido de golpe y la sacudida de pantalla (`sound.playSwordClash()` + `setHeroMovement('shake')`).
  4. Tras 500ms adicionales, el efecto de impacto se desvanece y el arquero regresa a su postura de guardia.

---

## 4. Reglas del Contenedor en `CombatView.tsx`

* **Nunca usar `overflow-hidden` ni `max-w-full`** en la caja del sprite: esto cortaba los extremos de arcos y báculos y reducía la escala de los personajes.
* **Clases aprobadas para el sprite**:
  ```tsx
  className={`${
    encounter.enemyScale === 'giant' ? 'h-44 sm:h-52'
    : encounter.enemyScale === 'large' ? 'h-34 sm:h-40'
    : encounter.enemyScale === 'small' ? 'h-20 sm:h-24'
    : 'h-28 sm:h-32'
  } w-auto object-contain pixel-art-chunky select-none pointer-events-none`}
  ```
* El uso de `h-28 sm:h-32` con `w-auto` y `items-end` en el contenedor padre garantiza que los pies toquen exactamente el suelo y que tanto el héroe como los enemigos compartan la misma escala monumental.

---

## 5. Script Reutilizable de Extracción

El script `scripts/process_sprites_pipeline.py` automatiza la inundación exterior (*floodfill BFS*), eliminación de ruido, escala proporcional con filtro `point` (para preservar el pixel art nítido) y montaje sobre el lienzo de 320px de alto.
