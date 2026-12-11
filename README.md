# Robótica Móvil y Manipuladores — Ciberfísicos 2026-A

<p align="center">
  <img src="https://img.shields.io/badge/ROS_2-Robotics-22314E?style=for-the-badge&logo=ros" alt="ROS 2">
  <img src="https://img.shields.io/badge/Gazebo-Jetty-7B61A8?style=for-the-badge" alt="Gazebo Jetty">
  <img src="https://img.shields.io/badge/Navigation-Nav2-2E8B57?style=for-the-badge" alt="Nav2">
  <img src="https://img.shields.io/badge/Manipulation-MoveIt_2-CC5500?style=for-the-badge" alt="MoveIt 2">
</p>

<p align="center">
  <strong>Repositorio académico · Semestre 2026-A</strong><br>
  Modelado · Simulación · Navegación · Manipulación
</p>

Repositorio de referencia del material de ROS 2 organizado durante el semestre 2026-A. Reúne paquetes de descripción, visualización, simulación, navegación y manipulación robótica, además de los reportes técnicos correspondientes a los dos robots construidos: el robot móvil diferencial y el manipulador Interbotix PX150.

> **Alcance de la documentación.** Se describen con mayor detalle el robot diferencial y el PX150, ya que son los dos sistemas que se construyeron y cuentan con reportes técnicos. Los demás paquetes se conservan como parte del material del curso; su integración y funcionamiento deben considerarse sujetos a verificación.

<p align="center">
  <img src="assets/robot-diferencial/05-mapa-nav2-gazebo.png" alt="Robot diferencial: mapa cargado en Nav2 y simulación en Gazebo" width="49%">
  <img src="assets/px150/03-simulacion-gazebo-moveit.png" alt="Manipulador PX150: simulación en Gazebo y MoveIt 2" width="49%">
</p>
<p align="center"><sub>Izquierda: robot diferencial con Nav2 y Gazebo. Derecha: manipulador PX150 con Gazebo y MoveIt 2.</sub></p>

## Índice de este README

| Sección | Contenido |
|---|---|
| [Contenido](#contenido) · [Vista general](#vista-general-de-los-sistemas) | Sistemas, paquetes y esquema conceptual |
| [1. Robot móvil diferencial](#1-robot-móvil-diferencial) | Descripción, galería, paquetes, ejecución y reporte |
| [2. Manipulador Interbotix PX150](#2-manipulador-interbotix-px150) | Descripción, galería, paquetes, ejecución y reporte |
| [3. Paquetes complementarios](#3-paquetes-complementarios) | Control, comandos MoveIt y utilidades UR |
| [4. Organización del repositorio](#4-organización-del-repositorio) | Estructura de carpetas y uso con colcon |
| [5. Consideraciones de uso](#5-consideraciones-de-uso) | Alcance de la verificación |
| [6. Guía de Git y GitHub](#6-guía-de-git-y-github-contenido-del-readme-original) | Contenido conservado del README original |

## Navegación del repositorio

| Carpeta / archivo | Contenido |
|---|---|
| [`robot_diferencial/`](robot_diferencial/) | Paquetes `simple_diff_robot_*`: descripción, simulación y navegación. |
| [`manipulador_px150/`](manipulador_px150/) | Paquetes `custom_interbotix_xarms_*`: descripción, bringup y MoveIt 2. |
| [`complementarios/`](complementarios/) | `interbotix_arms_controller`, `moveit_robot_commander_cpp`, `ur_manipulators_helpers`. |
| [`reports/`](reports/README.md) | Reportes técnicos de los dos robots (PDF y DOCX). |
| [`assets/`](assets/) | Capturas utilizadas en este README, agrupadas por robot. |
| [`docs/`](docs/) | [Cambios de fusión del robot diferencial](docs/CAMBIOS_FUSION_ROBOT_DIFERENCIAL.md) y [README anterior](docs/README_ANTERIOR.md). |
| [`archive/`](archive/) | Archivo comprimido `CiberFisicos-26-unificado.zip`. |

## Contenido

| Sistema / área | Ubicación y paquetes | Función |
|---|---|---|
| Robot móvil diferencial | `robot_diferencial/`: `simple_diff_robot_description`, `simple_diff_robot_gz_bringup`, `simple_diff_robot_navigation` | Modelo del robot, simulación en Gazebo, sensores, SLAM y navegación con Nav2. |
| Manipulador PX150 | `manipulador_px150/`: `custom_interbotix_xarms_description`, `custom_interbotix_xarms_bringup`, `custom_interbotix_xarms_moveit` | Modelo del brazo, visualización, simulación, controladores y planificación de movimiento con MoveIt 2. |
| Control y utilidades | `complementarios/`: `interbotix_arms_controller`, `moveit_robot_commander_cpp`, `ur_manipulators_helpers` | Ejemplos y herramientas complementarias para control de manipuladores, comandos MoveIt y utilidades de robótica. |
| Reportes | `reports/` (PDF y DOCX) | Documentación técnica de los dos robots construidos. |

## Vista general de los sistemas

El material se organiza alrededor de dos plataformas robóticas con enfoques distintos:

```mermaid
flowchart TB
    A["Workspace ROS 2 · Ciberfísicos 2026-A"]
    A --> B["Robot móvil diferencial"]
    A --> C["Manipulador Interbotix PX150"]
    B --> B1["URDF / Xacro"]
    B --> B2["Gazebo Jetty"]
    B --> B3["Sensores · SLAM Toolbox · Nav2"]
    C --> C1["URDF / Xacro"]
    C --> C2["Gazebo · ros2_control"]
    C --> C3["MoveIt 2 · Planificación"]
    B1 --> B2 --> B3
    C1 --> C2 --> C3
```

<p align="center">
  <sub>Esquema conceptual de los componentes documentados; no representa una prueba de ejecución conjunta.</sub>
</p>

## 1. Robot móvil diferencial

### Descripción

Robot móvil de tracción diferencial modelado mediante URDF/Xacro. El modelo incluye una cámara y un sensor LiDAR, además de los elementos necesarios para publicar los estados del robot y visualizarlo en RViz.

El conjunto de paquetes contempla tres niveles de uso:

- **Descripción y visualización:** genera el modelo del robot, publica sus transformaciones y permite inspeccionar articulaciones en RViz.
- **Simulación:** inicia el robot en Gazebo Jetty y configura el puente entre los mensajes de Gazebo y ROS 2, incluyendo datos como odometría y sensores.
- **Navegación:** integra SLAM Toolbox y Nav2 para construir un mapa a partir de los sensores y realizar navegación autónoma. El archivo `cartographer.launch.py` utiliza realmente SLAM Toolbox; el nombre se conserva por compatibilidad con el paquete.

### Galería del robot diferencial

Las siguientes capturas proceden de las evidencias incluidas en el reporte técnico y se organizan según la etapa del sistema.

| Modelo y simulación | Integración de Gazebo con ROS 2 |
|---|---|
| ![Modelo del robot diferencial en URDF Studio](assets/robot-diferencial/01-modelo-urdf-studio.png) | ![Robot diferencial en Gazebo y RViz con marco odom](assets/robot-diferencial/02-gazebo-rviz-odom.png) |
| *Modelo URDF: enlaces y articulaciones móviles.* | *Visualización del robot en Gazebo y RViz.* |

| Comunicación y sensores | Navegación |
|---|---|
| ![Flujo de datos entre Gazebo, el puente y ROS 2](assets/robot-diferencial/03-flujo-gazebo-ros2.png) | ![Lecturas del LiDAR durante SLAM](assets/robot-diferencial/04-lecturas-lidar-slam.png) |
| *Flujo de datos entre Gazebo, el puente y los nodos ROS 2.* | *Lecturas del LiDAR representadas durante la prueba de SLAM.* |

<p align="center">
  <img src="assets/robot-diferencial/05-mapa-nav2-gazebo.png" alt="Mapa cargado en Nav2 y Gazebo" width="85%">
</p>
<p align="center"><em>Mapa cargado en Nav2 y visualización de la simulación en Gazebo.</em></p>

### Paquetes

| Paquete | Responsabilidad |
|---|---|
| `simple_diff_robot_description` | Archivos URDF/Xacro, geometrías, sensores, configuración de RViz y lanzamiento de visualización. |
| `simple_diff_robot_gz_bringup` | Inicio de Gazebo, inserción del robot y configuración de `ros_gz_bridge`. |
| `simple_diff_robot_navigation` | Lanzamientos que integran simulación con Nav2, o simulación con SLAM Toolbox y Nav2. |

### Ejecución

Los comandos siguientes se ejecutan desde la raíz de un workspace ROS 2 que contenga estos paquetes dentro de `src/`. Antes de ejecutarlos deben estar instaladas las dependencias correspondientes a la distribución ROS 2 utilizada, Gazebo Jetty, Nav2 y SLAM Toolbox.

**Compilar el conjunto del repositorio:**

```bash
cd ~/ros2_ws
source /opt/ros/<ros_distro>/setup.bash
rosdep install --from-paths src --ignore-src -r -y
colcon build
source install/setup.bash
```

Sustituir `<ros_distro>` por la distribución instalada. Si se desea compilar únicamente los paquetes del robot diferencial:

```bash
colcon build --packages-select \
  simple_diff_robot_description \
  simple_diff_robot_gz_bringup \
  simple_diff_robot_navigation
source install/setup.bash
```

**Visualización del modelo en RViz:**

```bash
ros2 launch simple_diff_robot_description display.launch.py
```

**Simulación en Gazebo:**

```bash
ros2 launch simple_diff_robot_gz_bringup gz_sim.launch.py
```

El lanzamiento utiliza `empty.sdf` como mundo predeterminado. Para utilizar otro mundo, se puede indicar su ruta:

```bash
ros2 launch simple_diff_robot_gz_bringup gz_sim.launch.py world:=/ruta/al/mundo.sdf
```

**Control manual en simulación:** con Gazebo en ejecución, abrir otra terminal, cargar el workspace y ejecutar:

```bash
source /opt/ros/<ros_distro>/setup.bash
source ~/ros2_ws/install/setup.bash
ros2 run teleop_twist_keyboard teleop_twist_keyboard
```

**SLAM y navegación:** para iniciar la simulación junto con SLAM Toolbox y Nav2:

```bash
ros2 launch simple_diff_robot_navigation cartographer.launch.py
```

Para iniciar la simulación con Nav2 utilizando un mapa existente:

```bash
ros2 launch simple_diff_robot_navigation navigator.launch.py map:=/ruta/al/mapa.yaml
```

Los lanzamientos de navegación dependen de que los paquetes y archivos de configuración requeridos estén instalados y disponibles. El mundo vacío sirve para comprobar el inicio de la simulación, pero no proporciona obstáculos suficientes para generar un mapa útil; para SLAM se requiere un entorno con elementos detectables por el LiDAR.

### Reporte técnico

- [Reporte del robot diferencial (PDF)](reports/Reporte_Robot_Diferencial.pdf)
- [Reporte editable del robot diferencial (DOCX)](reports/Reporte_Robot_Diferencial.docx)

## 2. Manipulador Interbotix PX150

### Descripción

Manipulador robótico de escritorio de la familia Interbotix, con modelo articulado y pinza. El repositorio incluye la descripción del robot, sus mallas, configuración de controladores y una configuración de MoveIt 2 para visualizar el brazo y planificar movimientos.

El conjunto contempla visualización del modelo, simulación en Gazebo mediante `ros2_control` y `gz_ros2_control`, carga de controladores para las articulaciones y la pinza, y planificación de trayectorias mediante MoveIt 2.

### Galería del manipulador PX150

Las capturas muestran el modelo, la configuración de planificación y la integración de la simulación descrita en el reporte.

| Modelo en RViz | Planificación con MoveIt 2 |
|---|---|
| ![PX150 en RViz con joint state publisher GUI](assets/px150/04-modelo-rviz-joint-state.png) | ![PX150 en MoveIt 2 con el grupo arm](assets/px150/02-planificacion-moveit2.png) |
| *Visualización del modelo y ajuste de articulaciones.* | *Panel MotionPlanning para el grupo de planificación arm.* |

| Arquitectura de integración | Simulación integrada |
|---|---|
| ![Diagrama de secuencia Gazebo ros2 control y MoveIt para PX150](assets/px150/01-arquitectura-gazebo-control-moveit.png) | ![PX150 en Gazebo y MoveIt 2](assets/px150/03-simulacion-gazebo-moveit.png) |
| *Secuencia de inicio de Gazebo, ros2_control y MoveIt 2.* | *Vista del PX150 en el entorno de simulación e interfaz de MoveIt 2.* |

### Paquetes

| Paquete | Responsabilidad |
|---|---|
| `custom_interbotix_xarms_description` | Modelo URDF/Xacro del PX150, mallas, configuración de controladores y visualización. |
| `custom_interbotix_xarms_bringup` | Lanzamiento integrado de Gazebo, publicación del modelo, controladores y componentes de MoveIt 2. |
| `custom_interbotix_xarms_moveit` | Grupos de planificación, límites articulares, cinemática, controladores y configuración de RViz para MoveIt 2. |

### Ejecución

Los comandos se ejecutan desde la raíz del workspace, después de compilar los paquetes y cargar el entorno ROS 2.

**Visualización del modelo:**

```bash
ros2 launch custom_interbotix_xarms_description display.launch.py
```

**Simulación integrada con Gazebo y MoveIt 2:**

```bash
ros2 launch custom_interbotix_xarms_bringup custom_interbotix_gz.launch.py
```

El lanzamiento integrado utiliza el reloj de simulación por defecto. Requiere las dependencias de Gazebo, `gz_ros2_control`, los controladores de ROS 2 y MoveIt 2.

**Demostración de planificación de MoveIt 2:**

```bash
ros2 launch custom_interbotix_xarms_moveit demo.launch.py
```

La demostración de MoveIt y la simulación física son flujos distintos: la primera permite trabajar con el entorno de planificación; el lanzamiento integrado incorpora Gazebo y los controladores configurados para el PX150.

### Reporte técnico

- [Reporte PX150 con MoveIt 2 (PDF)](reports/Reporte_PX150_MoveIt.pdf)
- [Reporte editable PX150 con MoveIt 2 (DOCX)](reports/Reporte_PX150_MoveIt.docx)

## 3. Paquetes complementarios

Los siguientes paquetes también se conservan en el repositorio. Su presencia permite consultar el código y las configuraciones disponibles, pero no implica que todas sus funciones hayan sido ejecutadas o verificadas como un sistema integrado.

| Paquete | Descripción general |
|---|---|
| `interbotix_arms_controller` | Nodos Python de ROS 2 orientados al envío de comandos a manipuladores Interbotix mediante sus interfaces de mensajes. |
| `moveit_robot_commander_cpp` | Paquete C++ que utiliza la interfaz de planificación de MoveIt para interactuar programáticamente con un robot. |
| `ur_manipulators_helpers` | Colección de utilidades para manipuladores Universal Robots: comunicación RTDE y RoboDK, cinemática, trayectorias, visión, captura de datos y herramientas de apoyo. Incluye documentación propia en `ur_manipulators_helpers/robot_utils/README.md`. |

## 4. Organización del repositorio

```text
2026_A_Robotica_Movil_CiberFisicos_-Sosa-_Propio/
├── README.md
├── .gitignore
├── robot_diferencial/
│   ├── simple_diff_robot_description/
│   ├── simple_diff_robot_gz_bringup/
│   └── simple_diff_robot_navigation/
├── manipulador_px150/
│   ├── custom_interbotix_xarms_description/
│   ├── custom_interbotix_xarms_bringup/
│   └── custom_interbotix_xarms_moveit/
├── complementarios/
│   ├── interbotix_arms_controller/
│   ├── moveit_robot_commander_cpp/
│   └── ur_manipulators_helpers/
├── reports/                  # Reportes técnicos (PDF y DOCX)
├── assets/                   # Capturas por robot
│   ├── robot-diferencial/
│   └── px150/
├── docs/                     # Cambios de fusión y README anterior
└── archive/                  # CiberFisicos-26-unificado.zip
```

Las carpetas `robot_diferencial/`, `manipulador_px150/` y `complementarios/` solo agrupan paquetes; cada paquete conserva su `package.xml` y su estructura interna. Para utilizarlos con colcon, se recomienda clonar el repositorio dentro de la carpeta `src` de un workspace. Colcon busca paquetes de forma recursiva, por lo que no es necesario mover las carpetas:

```text
ros2_ws/
└── src/
    └── 2026_A_Robotica_Movil_CiberFisicos_-Sosa-_Propio/
```

Los reportes se encuentran en [`reports/`](reports/README.md) en dos formatos: PDF para consulta y DOCX para edición. El archivo comprimido `CiberFisicos-26-unificado.zip` se conserva en `archive/`, y el documento [`CAMBIOS_FUSION_ROBOT_DIFERENCIAL.md`](docs/CAMBIOS_FUSION_ROBOT_DIFERENCIAL.md), que registra las modificaciones realizadas al conjunto de paquetes del robot diferencial, en `docs/`.

## 5. Consideraciones de uso

- La compilación y ejecución dependen de las versiones compatibles de ROS 2 y de las dependencias externas de cada paquete.
- Los comandos de esta página describen los puntos de entrada definidos por los archivos de lanzamiento presentes en el repositorio; no constituyen una certificación de ejecución en cualquier distribución o equipo.
- En el robot diferencial, las modificaciones de integración y los aspectos que no se ejecutaron en un entorno ROS 2 se detallan en [CAMBIOS_FUSION_ROBOT_DIFERENCIAL.md](docs/CAMBIOS_FUSION_ROBOT_DIFERENCIAL.md).
- Para el PX150, la configuración de simulación y planificación se encuentra distribuida entre los paquetes de descripción, bringup y MoveIt 2.


---

## 6. Guía de Git y GitHub (contenido del README original)

Esta sección conserva la guía práctica que acompañaba al repositorio antes de la reorganización. Está dirigida a quienes trabajan mediante un fork y necesitan mantener su copia sincronizada con el repositorio principal, organizar cambios y enviar contribuciones.

> **Nota:** las instrucciones de esta guía son generales. Antes de ejecutar comandos destructivos como `git clean` o `git restore`, revisa qué archivos se verán afectados. La copia histórica completa del README anterior se conserva en [docs/README_ANTERIOR.md](docs/README_ANTERIOR.md).

### 6.1 Fork y personalización

Un *fork* permite crear una copia del repositorio en tu cuenta de GitHub. Los cambios que hagas en esa copia no modifican el repositorio original.

1. Abre el repositorio en GitHub y selecciona **Fork**.
2. Elige tu cuenta como destino.
3. Clona tu fork dentro de la carpeta `src` de tu workspace ROS 2:

```bash
cd ~/ros2_ws/src
git clone https://github.com/<tu-usuario>/<nombre-del-repositorio>.git
cd <nombre-del-repositorio>
```

4. Crea una rama para trabajar sin modificar directamente `main`:

```bash
git switch -c <nombre-de-tu-rama>
```

5. Guarda y publica tus cambios:

```bash
git add .
git commit -m "docs: describe tus cambios"
git push -u origin <nombre-de-tu-rama>
```

### 6.2 Guía rápida de Git

| Objetivo | Comando | Función |
|---|---|---|
| Revisar el estado | `git status` | Muestra archivos modificados, preparados y sin seguimiento. |
| Descartar cambios locales de un archivo | `git restore <archivo>` | Recupera la versión del último commit; descarta cambios no confirmados. |
| Previsualizar limpieza | `git clean -nd` | Muestra qué archivos no rastreados se eliminarían. |
| Eliminar archivos no rastreados | `git clean -fd` | Elimina archivos y carpetas no rastreados. Usar solo después de revisar la previsualización. |
| Eliminar una rama local ya integrada | `git branch -d <rama>` | Borra una rama local que ya fue fusionada. |
| Limpiar referencias remotas obsoletas | `git remote prune origin` | Elimina referencias locales a ramas que ya no existen en el remoto. |
| Consultar remotos | `git remote -v` | Muestra las URL de `origin` y `upstream`. |

### 6.3 Conectar y sincronizar con el repositorio principal

En este flujo, `origin` representa tu fork y `upstream` el repositorio original del curso. El remoto `upstream` se agrega una sola vez:

```bash
git remote add upstream <URL-del-repositorio-original>
git remote -v
```

Para traer actualizaciones del repositorio principal e incorporarlas a tu rama local `main`:

```bash
git fetch upstream
git switch main
git merge upstream/main
git push origin main
```

Si estás trabajando en una rama personal y quieres incorporar los cambios recientes de `upstream/main`, puedes actualizarla mediante rebase:

```bash
git switch <tu-rama>
git fetch upstream
git rebase upstream/main
```

Resuelve cualquier conflicto antes de continuar. No ejecutes `rebase` sobre una rama compartida sin coordinarlo con las demás personas que la utilizan.

### 6.4 Flujo conceptual: upstream, origin y copia local

```mermaid
flowchart TB
    U["Repositorio principal del curso<br/>upstream"]
    O["Fork personal en GitHub<br/>origin"]
    L["Clon local<br/>equipo de trabajo"]
    U -->|"git fetch upstream<br/>git merge upstream/main"| L
    L -->|"git push origin"| O
    O -->|"git clone / git pull"| L
    O -.->|"Pull Request"| U
```

- **upstream:** repositorio principal del curso, del que se reciben actualizaciones.
- **origin:** fork personal, donde se publican las ramas y commits propios.
- **clon local:** copia de trabajo en el equipo donde se editan y prueban los paquetes.
- **Pull Request:** propuesta para integrar cambios del fork en el repositorio principal.

### 6.5 Crear y enviar un Pull Request

1. Actualiza tu rama `main` desde `upstream`.
2. Crea una rama específica para la actividad.
3. Agrega y confirma los cambios con commits descriptivos.
4. Publica la rama en tu fork.
5. En GitHub, selecciona **Compare & pull request** y revisa que la rama destino (*base*) sea el repositorio principal y la rama de origen (*compare*) sea tu rama personal.
6. Describe los cambios y envía el Pull Request.

Ejemplo de flujo completo:

```bash
# Sincronizar main con el repositorio principal
git switch main
git fetch upstream
git merge upstream/main
git push origin main

# Crear una rama para la actividad
git switch -c feature/kinematics-controller

# Registrar los cambios
git add .
git commit -m "feat: implement analytical inverse kinematics solver"

# Publicar la rama
git push -u origin feature/kinematics-controller
```

### 6.6 Buenas prácticas para los mensajes de commit

Se recomienda utilizar el formato **Conventional Commits**:

```text
<tipo>: <descripción breve en presente>
```

| Tipo | Uso | Ejemplo |
|---|---|---|
| `feat:` | Nueva función o capacidad. | `feat: add trajectory controller for arm` |
| `fix:` | Corrección de un error. | `fix: correct lidar sensor orientation in urdf` |
| `docs:` | Cambios de documentación. | `docs: update build instructions in readme` |
| `refactor:` | Reestructuración sin cambiar el comportamiento esperado. | `refactor: modularize motor node functions` |
| `test:` | Incorporación o actualización de pruebas. | `test: add unit tests for inverse kinematics` |

Procura que cada commit represente un cambio coherente, que su mensaje describa la modificación y que no mezcle archivos ajenos a la actividad.

### 6.7 Consulta del README anterior

El archivo [README_ANTERIOR.md](docs/README_ANTERIOR.md) conserva el texto original que estaba en la portada antes de la reorganización. Se mantiene como referencia histórica; para instrucciones vigentes de instalación, compilación y ejecución de los robots, consulta las secciones principales de este README.
