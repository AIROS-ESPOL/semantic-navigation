# Cómo contribuir al proyecto

Esta guía te lleva desde tu primera copia del repositorio hasta un cambio revisado en GitHub. 

Si recién estás aprendiendo Git, empieza por el **ejemplo de documentación**: agregar al README un enlace a esta guía cuando haga falta. 

Para contribuir con código de robótica, sigue también el **ejemplo de ROS 2**.

**Repositorio del proyecto** · [AIROS-ESPOL/semantic-navigation](https://github.com/AIROS-ESPOL/semantic-navigation)

## 1. Prepara tu computadora y tu cuenta

Los comandos se ejecutan en una terminal Bash de Ubuntu.

1. Inicia sesión en GitHub con tu **cuenta personal** y abre el repositorio del proyecto. Comprueba que arriba diga `AIROS-ESPOL / semantic-navigation`. Si recibiste una invitación, acéptala. Para publicar ramas directamente, necesitas acceso de escritura al repositorio.
2. Verifica si tienes Git y GitHub CLI. `git` trabaja con tu copia del proyecto. `gh` te ayuda a iniciar sesión en GitHub desde la terminal.

   ```bash
   git --version
   gh --version
   ```

   Si alguno responde `command not found`, instala las herramientas en Ubuntu:

   ```bash
   sudo apt update
   sudo apt install git gh
   ```

3. Comprueba con qué cuenta está autenticada la terminal:

   ```bash
   gh auth status --hostname github.com
   ```

   Si aparece tu cuenta correcta como activa, pasa directamente a `gh auth setup-git`. Si falta iniciar sesión, ejecuta lo siguiente, sigue las instrucciones en el navegador e inicia sesión con la cuenta que tiene acceso a AIROS:

   ```bash
   gh auth login --hostname github.com --git-protocol https --web
   ```

   Cuando termine el inicio de sesión, configura Git para usar esas credenciales:

   ```bash
   gh auth setup-git --hostname github.com
   ```

> **📸 Captura 01 pendiente · `01-acceso-repositorio.png`.** En GitHub, abre la pestaña **Code** del repositorio. Muestra el nombre de la organización, el nombre del repositorio, el selector de rama `main` y el botón verde **Code**.

## 2. Clona el repositorio

Clonar es crear una copia local del repositorio, con sus archivos y su historial. En GitHub, pulsa **Code → HTTPS**. La dirección debe coincidir con la del comando de abajo.

```bash
mkdir -p ~/AIROS
cd ~/AIROS
git clone https://github.com/AIROS-ESPOL/semantic-navigation.git
cd semantic-navigation
pwd
git remote -v
git status
```

Comprueba estas tres cosas:

| Comando | Qué debes ver |
| --- | --- |
| `pwd` | Una ruta que termina en `/AIROS/semantic-navigation`. |
| `git remote -v` | `origin` seguido de una URL que contiene `AIROS-ESPOL/semantic-navigation` para `fetch` y `push`. |
| `git status` | La rama actual, normalmente `main`, y un directorio de trabajo limpio si acabas de clonar. |

`origin` es el nombre que Git asigna al remoto al clonar. Si ya tienes esta copia en tu computadora, entra en ella con `cd ~/AIROS/semantic-navigation` y sigue desde ahí.

> **📸 Captura 02 pendiente · `02-clonar-y-verificar.png`.** En la terminal, muestra las salidas de `pwd`, `git remote -v` y `git status` inmediatamente después de clonar. Señala la ruta local y la URL de AIROS.

## 3. Elige una tarea y crea una rama

Un **issue** describe el trabajo y cómo saber si quedó terminado. Un **pull request** o **PR** es la propuesta para integrar los cambios que hiciste.

1. En el repositorio de GitHub, abre **Issues** y busca tu tarea. Si hace falta registrarla, pulsa **New issue**. Escribe un título, el cambio esperado y una forma de verificarlo.
2. Abre el issue y toma nota de su número. Si te lo asignaron, puedes comprobarlo en **Assignees**.
3. Elige uno de estos recorridos. Usa el número de tu issue en el nombre de la rama.

| Recorrido | Ejemplo de tarea | Cómo se comprueba |
| --- | --- | --- |
| **A. Documentación** | Agregar al README un enlace a la guía de contribución ya incorporada al repo. | En la vista previa del README, pulsar el enlace y llegar a esta guía. |
| **B. ROS 2** | Incorporar o actualizar un paquete de percepción. | Compilar el paquete, arrancar el nodo y verificar su salida con una entrada conocida. |

> **📸 Captura 03 pendiente · `03-issue-y-criterio.png`.** Abre un issue real. Deja visibles su número, su título y el criterio que permitirá a otro integrante comprobar la entrega.

Desde la raíz del repo, ejecuta `git status`. Si aparecen cambios de otra tarea, vuelve primero a esa tarea y guárdalos en su rama antes de continuar. Con el directorio limpio, actualiza `main`:

```bash
git switch main
git pull --ff-only
```

`main` es la rama donde el equipo integra el trabajo revisado. `git pull --ff-only` actualiza tu copia de esa rama con los cambios publicados cuando Git puede avanzar directamente. Si Git indica que las ramas divergieron, consulta con el equipo antes de seguir y conserva tu copia local.

Crea **una** de estas ramas. Aquí `12` y `27` son números de ejemplo:

```bash
# A. Si tu tarea es añadir el enlace al README
git switch -c docs/12-enlace-guia
```

```bash
# B. Si tu tarea es incorporar un paquete de percepción
git switch -c feat/27-percepcion-semantica
```

Ejecuta `git status` otra vez. La primera línea debe mostrar la rama que acabas de crear. Haz tus ediciones cuando veas ese nombre.

> **📸 Captura 04 pendiente · `04-crear-rama.png`.** Muestra `git switch main`, `git pull --ff-only`, el comando que crea la rama y el `git status` final. Resalta el nombre de la rama de trabajo.

## 4A. Primera contribución sin ROS 2

Supongamos que `CONTRIBUTING.md` ya está en la raíz del repositorio y que el README todavía carece del enlace. Si el enlace ya existe, toma otro issue pequeño de documentación y aplica los mismos pasos al archivo indicado en ese issue.

1. Abre `README.md` en tu editor. Desde la terminal puedes usar `nano README.md`. En Nano, guarda con **Ctrl+O**, pulsa **Enter** y sal con **Ctrl+X**.
2. Agrega estas líneas en una sección apropiada. Si ya existe una sección **Contribuir**, agrega solo el enlace dentro de ella.

   ```markdown
   ## Contribuir

   Sigue la [guía de contribución](CONTRIBUTING.md) para preparar y revisar tus cambios.
   ```

3. Guarda y ejecuta `git diff -- README.md`. Las líneas añadidas empiezan con `+`. Comprueba que los dos archivos están en la raíz con `ls README.md CONTRIBUTING.md`. Cuando publiques la rama, podrás probar el enlace en GitHub siguiendo la sección 6.

> **📸 Captura 05 pendiente · `05-editar-y-revisar-readme.png`.** Muestra el enlace en el editor y la salida de `git diff -- README.md` con las líneas añadidas.

Con este cambio listo, sigue en **5. Guarda un commit y publica tu rama**.

## 4B. Primera contribución con un paquete de ROS 2

### Reconoce qué vas a subir

| Término | En este proyecto |
| --- | --- |
| **Workspace** | La carpeta raíz `semantic-navigation`. Ahí ejecutas `colcon`. |
| **Paquete** | La carpeta de código de un módulo dentro de `src/`. Su archivo `package.xml` identifica el paquete y declara sus dependencias. |
| **Nodo** | Un programa de ROS 2 que se ejecuta. Por ejemplo, un nodo de percepción puede recibir una imagen y publicar una máscara. |
| **Tópico** | Un canal con nombre por el que se intercambian mensajes. En un ejemplo, el nodo recibe imágenes en `/rgb`. |

### Prepara ROS 2 la primera vez

Pide al equipo la distribución de ROS 2 que usarán o verifícala en el README del proyecto. Los comandos de este ejemplo usan **ROS 2 Jazzy en Ubuntu 24.04**. Si el proyecto usa otra distribución, instala y carga la que te indique el equipo.

Si todavía no tienes ROS 2, sigue la instalación oficial de Jazzy para Ubuntu e instala las herramientas de desarrollo del apartado correspondiente (`ros-dev-tools`). Una instalación **ROS-Base** basta para el ejercicio de terminal de esta guía. Para ejecutar el paquete del proyecto, sigue también los requisitos de simulador, visualizador o hardware que indique su README. [Instalación oficial de ROS 2 Jazzy en Ubuntu](https://docs.ros.org/en/jazzy/Installation/Ubuntu-Install-Debs.html)

Abre una terminal nueva y verifica el entorno:

```bash
source /opt/ros/jazzy/setup.bash
echo "$ROS_DISTRO"
ros2 pkg list
colcon --help
```

Debes ver `jazzy` si cargaste esa distribución, una lista de paquetes y la ayuda de `colcon`. Si `source` indica que el archivo no existe, comprueba qué versión tienes instalada con `ls /opt/ros`.

Prepara `rosdep` con los comandos siguientes si es tu primera instalación. `sudo rosdep init` se ejecuta una sola vez por instalación. Si indica que ya está inicializado, continúa con `rosdep update` como tu usuario.

```bash
sudo rosdep init
rosdep update
```

### Ejercicio opcional · Crea y ejecuta un paquete pequeño

Si es la primera vez que ejecutas un paquete de ROS 2, haz este ejercicio en una carpeta independiente. Verás los mismos pasos que usarás después con el paquete del proyecto.

```bash
mkdir -p ~/airos-ros2-practica/src
cd ~/airos-ros2-practica/src
ros2 pkg create demo_saludo --build-type ament_python --node-name saludo --license Apache-2.0
cd ..
colcon list
colcon build --symlink-install --packages-select demo_saludo
source install/setup.bash
ros2 run demo_saludo saludo
```

En `colcon list` debe aparecer `demo_saludo`. Al ejecutar `ros2 run`, debe aparecer un saludo y terminar el programa. El generador habrá creado `src/demo_saludo/package.xml` para describir el paquete y `src/demo_saludo/setup.py` para instalarlo y registrar su ejecutable. Mantén este ejercicio en `~/airos-ros2-practica`. [Crear un paquete de ROS 2](https://docs.ros.org/en/jazzy/Tutorials/Beginner-Client-Libraries/Creating-Your-First-ROS2-Package.html)

> **📸 Captura 06 pendiente · `06-ros2-primer-paquete.png`.** Muestra `demo_saludo` en la lista de `colcon`, el resumen de compilación y el saludo que imprime `ros2 run`.

### Incorpora el paquete real a tu rama

1. Abre **otra terminal** para empezar con un entorno limpio. Entra con `cd ~/AIROS/semantic-navigation` y ejecuta `git status`. Debe indicar tu rama de trabajo.
2. Busca el `package.xml` de tu módulo. Por ejemplo, si lo desarrollaste en `~/mi_workspace/src/airos_perception`, puedes comprobar la ubicación con `find ~/mi_workspace/src -name package.xml`. Sustituye esa ruta por la de tu workspace.
3. Si el paquete ya existe en el repo de AIROS, edita esa copia. Si es nuevo, copia al `src/` del proyecto la carpeta que contiene `package.xml`. Puedes hacerlo con el explorador de archivos. Al terminar, verifica el caso de ejemplo con `ls src/airos_perception/package.xml`.
4. Conserva el código, los archivos de compilación o instalación, las configuraciones y los archivos de lanzamiento que el paquete utiliza. Mantén fuera de los cambios la carpeta `.git` del proyecto de origen, credenciales y directorios generados como `build/`, `install/` y `log/`. Documenta cómo obtener las grabaciones, los modelos o los datos necesarios para la prueba.

> **📸 Captura 07 pendiente · `07-paquete-dentro-de-src.png`.** Abre el explorador de archivos del editor. Expande `src/` y el paquete real para mostrar su `package.xml`, su README y sus archivos de código.

En el README del paquete, escribe los **comandos exactos** de arranque y prueba. Incluye la entrada necesaria, cómo obtenerla, las dependencias externas y qué resultado debe observar el revisor. Si otros módulos usan tu salida, acuerden también el nombre de la interfaz, el tipo de mensaje y los marcos de referencia, unidades o QoS cuando correspondan.

### Compila y prueba el paquete real

Ejecuta los comandos desde `~/AIROS/semantic-navigation`. Sustituye `airos_perception` por el nombre que figura en la etiqueta `<name>` de tu `package.xml`. Espera a que termine correctamente cada comando antes de seguir.

```bash
source /opt/ros/jazzy/setup.bash
paquete=airos_perception
colcon list
rosdep install --from-paths src --ignore-src
colcon build --symlink-install --packages-up-to "$paquete"
source install/setup.bash
```

- Si el paquete aparece en `colcon list`, el workspace lo encontró. Si falta, comprueba que estás en la raíz del proyecto y que `package.xml` está dentro de su carpeta en `src/`.
- Si `rosdep` informa de una dependencia sin resolver, anota la clave que falta y revisa `package.xml` y las instrucciones del paquete. Si es una dependencia externa, confirma cómo la instala el equipo.
- Si `colcon build` muestra un fallo, lee el primer error del paquete que falló y corrígelo antes de ejecutar el nodo.
- Cuando compile, ejecuta el comando del README y usa una entrada conocida. Por ejemplo, para percepción, alimenta el nodo con una imagen de prueba, abre su salida y comprueba que la máscara tenga el tamaño esperado. Si la prueba requiere otra terminal, carga en ella ROS 2 y el `install/setup.bash` de este workspace.
- Si el nodo publica una máscara en un tópico, comprueba que lleguen mensajes. El siguiente ejemplo supone que el nodo está en ejecución, recibe imágenes y publica en `/semantic/mask`. Sustituye el nombre del tópico por el que indica el README de tu paquete.

```bash
ros2 topic list
ros2 topic info /semantic/mask
ros2 topic echo /semantic/mask --once --field width
```

`ros2 topic info` muestra el tipo de mensaje y el número de publicadores. El último comando espera un mensaje y muestra el ancho de la máscara. Compáralo con el ancho esperado y revisa la máscara en el visualizador indicado por el paquete. Si el comando sigue esperando, comprueba que el nodo está recibiendo imágenes. Puedes salir con **Ctrl+C**.

- Si hay pruebas automáticas, ejecútalas desde la misma terminal en la que definiste `paquete`:

```bash
colcon test --packages-select "$paquete" --return-code-on-test-failure
colcon test-result --test-result-base "build/$paquete" --verbose
```

> **📸 Captura 08 pendiente · `08-compilar-y-probar.png`.** Muestra el resumen de compilación y una evidencia de la prueba real. Para percepción, puede ser la imagen de entrada junto a la máscara producida. Usa el nombre real del paquete y de la escena o grabación.

## 5. Guarda un commit y publica tu rama

Ejecuta `git status` y confirma que estás en la rama del issue. Después, selecciona con `git add` los archivos que corresponden a ese cambio.

Para el ejemplo del README:

```bash
git add README.md
git diff --staged
git commit -m "Agrega el enlace a la guía de contribución"
```

Para el ejemplo del paquete, ajusta la ruta y el mensaje a tu tarea:

```bash
git add src/airos_perception/
git diff --staged
git commit -m "Agrega el paquete de percepción semántica"
```

Lee `git diff --staged` **antes** de ejecutar `git commit`. `git add` selecciona lo que entrará en el commit. `git diff --staged` muestra esa selección. `git commit` la guarda en tu historial local. Si abriste la vista interactiva del diff, pulsa **q** para salir. Si seleccionaste un archivo por error, usa `git restore --staged` seguido de su ruta para retirarlo de la selección y conservar tus ediciones.

Si Git pide identificar al autor del commit, configura estos datos dentro del repositorio y repite el commit. Sustituye el nombre y el correo por los tuyos:

```bash
git config --local user.name "Tu nombre"
git config --local user.email "TU_CORREO"
```

Publica la rama actual:

```bash
git branch --show-current
git log -1 --oneline
git push -u origin HEAD
```

La primera salida debe mostrar tu rama de trabajo y la segunda debe mostrar tu último commit. En este comando, `HEAD` indica a Git que publique la rama en la que estás. `-u` la vincula con su copia remota para poder usar `git push` la próxima vez. Si el push se completa, tu rama aparecerá en el selector de ramas de GitHub.

> **📸 Captura 09 pendiente · `09-commit-y-push.png`.** Muestra la rama actual, el mensaje del commit y el resultado del `push` donde se ve el mismo nombre de rama.

## 6. Abre el pull request en GitHub

1. Abre el repositorio y pulsa **Compare & pull request** si aparece el aviso. Si no aparece, entra en **Pull requests → New pull request**.
2. En **base** selecciona `main`, la rama que recibirá tus cambios. En **compare** selecciona tu rama de trabajo, por ejemplo `docs/12-enlace-guia` o `feat/27-percepcion-semantica`.
3. Mira el diff antes de crear el PR. Para el ejemplo A, debes ver el cambio del README. Para B, debes ver los archivos de tu paquete y los demás cambios que pertenecen a la tarea.
4. Escribe un título concreto. Por ejemplo, **Agrega el enlace a la guía de contribución**. Completa la descripción y pulsa **Create pull request**. Si todavía estás preparando el cambio y quieres pedir comentarios tempranos, usa **Create draft pull request**.
5. En el PR abierto, usa **Reviewers** para solicitar revisión a un compañero. Si cambias una interfaz de ROS 2, pide revisión a alguien del módulo que consume esa interfaz.

Para verificar el ejemplo A en el navegador, ve a **Code**, selecciona tu rama con el selector y busca la sección **Contribuir** en el README que aparece debajo de la lista de archivos. Pulsa **guía de contribución** y comprueba que se abre `CONTRIBUTING.md`.

> **📸 Captura 10 pendiente · `10-base-y-compare-pr.png`.** En la pantalla de creación del PR, muestra los selectores **base: main** y **compare: tu rama**, junto con el título de ejemplo. Esta es la captura para enseñar hacia dónde se propone integrar el cambio.

**Descripción de ejemplo para el README**

```markdown
## Qué cambia
Agregué un enlace a la guía de contribución desde el README principal.

## Cómo verificarlo
Abre README.md en la vista previa de esta rama y pulsa el enlace.
Debe abrir CONTRIBUTING.md.

## Issue relacionado
Closes #12
```

Para un paquete, conserva esos encabezados y coloca en **Cómo verificarlo** la distribución de ROS 2, el comando de compilación, el comando de arranque, la entrada de prueba y el resultado esperado. Indica cuáles pruebas ejecutaste y cuáles quedan pendientes. Usa `Closes #12` si el PR completa el issue. Si cubre solo parte del trabajo, escribe `Relacionado con #12`. [Vincular un PR con un issue](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue)

## 7. Revisa el cambio y responde al revisor

**Si te toca revisar:** abre **Files changed** y lee el diff. Sigue la prueba que describe el autor. Puedes comentar sobre una línea, indicando qué observaste y cómo comprobarlo. Por ejemplo: «Probé este comando y el nodo aparece, pero falta decir dónde descargar la imagen de prueba». Usa **Review changes** para dejar un comentario, solicitar cambios o aprobar cuando la prueba y el contenido estén listos.

> **📸 Captura 11 pendiente · `11-revisar-cambios.png`.** Abre **Files changed** de un PR real. Muestra una línea del diff y el botón para hacer un comentario sobre esa línea. Puedes mostrar **Review changes** en la misma toma.

**Si eres el autor:** permanece en tu rama, haz la corrección y publícala. Por ejemplo, si el comentario era sobre el enlace del README:

```bash
git status
git add README.md
git diff --staged
git commit -m "Corrige el enlace del README"
git push
```

El commit nuevo aparecerá en el **mismo PR**. Responde al comentario indicando qué corregiste y qué probaste. Cuando termine la revisión, quien tenga permisos puede integrar el PR desde GitHub, siguiendo las reglas del repositorio. Comprueba que el PR muestre **Merged**. Luego, con tu directorio de trabajo limpio, actualiza tu copia local:

```bash
git switch main
git pull --ff-only
```

> **📸 Captura 12 pendiente · `12-pr-integrado.png`.** Muestra el estado **Merged** en un PR real, su rama de destino y el cambio integrado en `main` si cabe en la toma.

## 8. Qué hacer si te atoras

| Mensaje o situación | Qué comprobar y cómo seguir |
| --- | --- |
| `fatal: not a git repository` | Ejecuta `pwd`. Entra con `cd ~/AIROS/semantic-navigation` y repite `git status`. |
| GitHub pide contraseña o aparece `Authentication failed` | Verifica `gh auth status --hostname github.com`. Con la cuenta correcta activa, ejecuta `gh auth setup-git --hostname github.com` y repite el push. |
| `Permission denied`, `403` o `Repository not found` | Comprueba la URL con `git remote -v` si ya clonaste. Abre el repo con esa misma cuenta en el navegador. Si la cuenta carece de acceso, pide al equipo que verifique tu invitación o permiso de escritura. |
| `nothing to commit` | Ejecuta `git status`. Comprueba que guardaste el archivo en la copia correcta y que lo seleccionaste con `git add`. Con `git log -1 --oneline` puedes ver si el cambio ya quedó registrado. |
| El PR muestra archivos ajenos a tu tarea | Revisa la rama **base**, la rama **compare** y el diff. Comprueba que creaste la rama desde `main` actualizada y consulta al equipo si hay commits de otro issue. |
| GitHub marca un conflicto con `main` | Guarda tus cambios, confirma que estás en la rama del PR y sigue el procedimiento de abajo. |

### Resolver un conflicto con `main`

Un conflicto aparece cuando Git necesita que una persona decida cómo combinar cambios. Desde la rama de tu PR, con el directorio limpio:

```bash
git fetch origin
git merge origin/main
git status
```

Si `git status` lista archivos en conflicto, abre uno y busca las marcas `<<<<<<<`, `=======` y `>>>>>>>`. Revisa ambos cambios y deja el contenido final que debe conservarse. Elimina las marcas y guarda. Repite esto para cada archivo. Selecciónalos con `git add` indicando sus rutas. Comprueba con `git status` que los conflictos quedaron resueltos, ejecuta `git commit`, repite la prueba del cambio y publícalo con `git push`. Si necesitas volver al punto anterior al intento de merge para consultar con el equipo, usa `git merge --abort` mientras el merge siga en curso.

## Cómo agregar las capturas a esta guía

Guarda los PNG en `docs/img/contribuir/`, con el nombre indicado en cada bloque **📸 Captura pendiente**. Cuando tengas una imagen, reemplaza su bloque por un enlace relativo como este:

```markdown
![Repositorio de AIROS con la rama main y el botón Code](docs/img/contribuir/01-acceso-repositorio.png)
```

Escribe en el texto alternativo lo que muestra cada captura. Antes de subir las imágenes, recórtalas para dejar visible la parte necesaria y oculta correos, códigos de inicio de sesión y credenciales. Revisa las imágenes desde la vista previa del PR junto con el archivo Markdown.
