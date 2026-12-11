# Fusión del robot diferencial (CiberFisicos-26 + src del equipo)

Base: el repositorio CiberFisicos-26 (cámara, LIDAR, bridge completo y navegación).
De la versión `src` del equipo, que sí arrancaba Gazebo, se tomó lo que hacía la diferencia.
Los paquetes del PX150 / MoveIt, `interbotix_arms_controller`, `moveit_robot_commander_cpp`
y `ur_manipulators_helpers` **no se modificaron**.

## Diagnóstico: por qué fallaba Gazebo en el repo

| # | Observado en los archivos | Repo original | `src` del equipo | Decisión |
|---|---|---|---|---|
| 1 | Mundo pasado a `gz_sim` | `my_first_home.sdf` (no existe en el repo) | `empty.sdf` | **Causa más probable del fallo.** Ahora el argumento `world` vale `empty.sdf` por defecto |
| 2 | Fixed Frame de RViz | `map` (solo existe con SLAM/AMCL) | `base_footprint` | `odom` en simulación, `map` desde los launch de navegación, `base_footprint` en `display.launch.py` |
| 3 | Colisión de las ruedas | esfera r = 0.10 | cilindro r = 0.10, l = 0.05 | Cilindro (igual al visual) |
| 4 | Sensores | cámara + LIDAR | ninguno | Se conservan los del repo |

## Cambios por archivo

**simple_diff_robot_gz_bringup**
- `launch/gz_sim.launch.py`: argumentos `world` (por defecto `empty.sdf`), `use_sim_time` (true),
  `use_rviz` (true) y `fixed_frame` (odom). `use_sim_time` se pasa a robot_state_publisher, RViz2 y al bridge.
  `create` usa `-name simple_diff_robot` explícito (coincide con el tópico `/model/simple_diff_robot/tf`
  del bridge) y aparece 2 cm sobre el piso. `on_exit_shutdown` cierra todo al cerrar Gazebo.
- `config/gz_bridge_config.yaml`: se agregó `/odom` (gz.msgs.Odometry → nav_msgs/msg/Odometry).
- `package.xml`: `exec_depend` de description, robot_state_publisher, xacro, rviz2, ros_gz_sim y ros_gz_bridge.

**simple_diff_robot_description**
- `urdf/mobile_base.xacro`: colisión de ruedas cilíndrica.
- `urdf/mobile_base_gazebo.xacro`: DiffDrive con `odom_topic` explícito y frecuencia de odometría de 30 Hz;
  el plugin Sensors usa `ogre2` de forma explícita.
- `urdf/camera.xacro`: `<frame_id>` → `<gz_frame_id>` y `<camera_info_camera>` → `<camera_info_topic>`
  (las etiquetas anteriores no son válidas en Gazebo Sim y se ignoraban).
- `launch/display.launch.py`: RViz con Fixed Frame `base_footprint` (sin Gazebo no hay `odom`).
- `package.xml`: descripción y `exec_depend` de joint_state_publisher_gui y rviz2.

**simple_diff_robot_navigation**
- `navigator.launch.py` y `cartographer.launch.py`: pasan `use_sim_time` y `fixed_frame:=map` a la simulación.
- `package.xml`: `exec_depend` de rclpy, geometry_msgs, nav2_bringup, nav2_simple_commander,
  slam_toolbox, tf_transformations y el bringup.

**README.md**: "Gazebo Harmonic" → "Gazebo Jetty"; nota de que `cartographer.launch.py` usa slam_toolbox.

## Cómo probar (en tu máquina, Ubuntu 24.04 + Gazebo Jetty)

```bash
cd ~/Workspaces/ciberfisicos_2026_ws
rm -rf build/simple_diff_robot_* install/simple_diff_robot_*
colcon build --packages-select simple_diff_robot_description simple_diff_robot_gz_bringup simple_diff_robot_navigation
source install/setup.bash

# 1) Solo simulación
ros2 launch simple_diff_robot_gz_bringup gz_sim.launch.py
#    con tu mundo:  world:=/ruta/absoluta/my_first_home.sdf

# 2) Mover el robot (otra terminal)
ros2 run teleop_twist_keyboard teleop_twist_keyboard

# 3) Comprobaciones
ros2 topic hz /scan        # ~10 Hz
ros2 topic hz /odom        # ~30 Hz
ros2 run tf2_ros tf2_echo odom base_footprint

# 4) SLAM + Nav2
ros2 launch simple_diff_robot_navigation cartographer.launch.py
```

## Validado aquí y pendiente de validar

- **Validado fuera de ROS:** el xacro se expande sin errores (7 links, 6 joints, 2 continuos), los .py
  compilan y el YAML del bridge se lee correctamente.
- **Sin validar:** no se ejecutó Gazebo, colcon ni Nav2 en este entorno.
- **Si Gazebo abre pero se cierra al aparecer el robot** (pasa en máquinas virtuales o sin GPU): el
  `gpu_lidar` y la cámara necesitan render. Prueba con `export LIBGL_ALWAYS_SOFTWARE=1`. Si el problema
  persiste, comenta temporalmente los includes de `camera.xacro` y `lidar.xacro` para aislar la falla.
- `empty.sdf` no tiene obstáculos, así que el LIDAR verá muy poco y el mapa de SLAM quedará vacío.
  Para mapear, usa tu `my_first_home.sdf` con `world:=` o agrégalo al repo en una carpeta `worlds/`.
