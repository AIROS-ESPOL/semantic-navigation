# Cómo contribuir al proyecto

Esta guía te acompañará desde la creación de tu primera copia local del repositorio hasta la integración de un cambio revisado en GitHub.

También puedes seguir esta guía a través de la siguiente [playlist](https://www.youtube.com/playlist?list=PLIdYtmtF5_Bo).

**Repositorio del proyecto** · [AIROS-ESPOL/semantic-navigation](https://github.com/AIROS-ESPOL/semantic-navigation)

## 1. Introducción

El método que utilizaremos será una versión simplificada del modelo de ramificación [GitFlow](https://www.atlassian.com/es/git/tutorials/comparing-workflows/gitflow-workflow).

Trabajaremos alrededor de una rama principal y crearemos una rama independiente por cada tarea que se nos asigne dentro del repositorio.

![modelo-ramificaciones](./assets/images/gitflow.jpeg)

El objetivo de esta guía es dar los primeros pasos hacia el desarrollo colaborativo de proyectos en GitHub de manera profesional.

## 2. Configuración de Git

1. Inicia sesión en GitHub con tu **cuenta personal** y abre el repositorio del proyecto: [AIROS-ESPOL/semantic-navigation](https://github.com/AIROS-ESPOL/semantic-navigation). Si recibiste una invitación, acéptala. Para publicar ramas directamente, necesitas tener permisos de escritura en el repositorio.

2. Verifica si tienes instalados Git y GitHub CLI. `git` te permite trabajar con tu copia local del proyecto, mientras que `gh` te permite interactuar con GitHub e iniciar sesión desde la terminal.

   ```bash
   git --version
   gh --version
   ```

   Si alguno de los comandos devuelve el mensaje `command not found`, instala las herramientas en Ubuntu:

   ```bash
   sudo apt update
   sudo apt install git gh
   ```

3. Comprueba con qué cuenta está autenticada la terminal:

   ```bash
   gh auth status --hostname github.com
   ```

   Si tu cuenta aparece como activa y es la correcta, pasa directamente al comando `gh auth setup-git`.

   Si todavía no has iniciado sesión, ejecuta el siguiente comando, sigue las instrucciones que aparecen en el navegador e inicia sesión con la cuenta que tiene acceso al repositorio de AIROS:

   ```bash
   gh auth login --hostname github.com --git-protocol https --web
   ```

   Una vez que hayas iniciado sesión, configura Git para que utilice esas credenciales:

   ```bash
   gh auth setup-git --hostname github.com
   ```

## 3. Clona el repositorio

Clonar un repositorio consiste en crear una copia local del proyecto en tu computadora, incluyendo sus archivos y su historial de cambios.

En GitHub, pulsa **Code → HTTPS**. La dirección que aparece debe coincidir con la del comando que se muestra a continuación.

![copiar_https](./assets/images/copy_clone.png)

Desde el directorio personal (home) de tu sistema, ejecuta los siguientes comandos:

```bash
mkdir -p ~/AIROS
cd ~/AIROS
git clone https://github.com/AIROS-ESPOL/semantic-navigation.git
cd semantic-navigation
git status
```

Comprueba que, al ejecutar `git status`, te encuentres en la rama principal del repositorio, normalmente llamada `main`.

![origin_main](./assets/images/origin_main.png)

`origin` es el nombre que Git asigna al repositorio remoto al realizar la clonación.

Si ya tienes una copia del repositorio en tu computadora, entra en ella con `cd ~/AIROS/semantic-navigation` y continúa desde ahí.

## 4. Crea una rama

Antes de crear una rama, debemos comprender dos conceptos importantes: ¿qué es un issue y qué es un pull request?

Un **issue** representa una tarea que puede asignarse a un integrante del equipo. Contiene la descripción del trabajo que se debe realizar y la forma de verificar que se ha completado correctamente.

Un **pull request** o **PR** es una propuesta para revisar e integrar los cambios que realizaste en tu rama de trabajo a la rama principal.

1. En el repositorio de GitHub, abre la sección **Issues** y busca tu tarea. Si necesitas registrarla, pulsa **New issue**. Escribe un título, describe el cambio esperado e indica cómo se puede verificar.

![create_issue](./assets/images/issue_create.png)

2. Abre el issue y toma nota de su número. Si te han asignado la tarea, puedes comprobarlo en la sección **Assignees**.

3. La primera tarea que debes crear será la siguiente:

| Tarea | Título | Cambio esperado y forma de verificarlo |
| --- | --- | --- |
| **Actualizar datos del equipo** | Agregar al README los datos de un miembro del equipo. | Visualizar los datos de [nombre] en la vista previa del README. |

![issue_number](./assets/images/issue_number.png)

Desde la raíz del repositorio, ejecuta `git status`. Si aparecen cambios correspondientes a otra tarea, vuelve primero a esa tarea y guárdalos en su rama antes de continuar.

Una vez que tu directorio de trabajo esté limpio, actualiza la rama `main`:

```bash
git switch main
git pull --ff-only
```

`main` es la rama principal del proyecto, en la que se integra el trabajo que ha sido revisado.

`git pull --ff-only` actualiza tu copia local de la rama con los cambios publicados en el repositorio remoto, siempre que Git pueda avanzar directamente sin realizar una fusión adicional.

Si Git indica que las ramas han divergido, consulta con el equipo antes de continuar y conserva tu copia local.

Crea una rama para el issue que creaste o que tengas asignado, siguiendo la siguiente nomenclatura:

```bash
# Nomenclatura
git switch -c [prefijo]/[numero-issue]-[nombre-corto-descriptivo]

# Ejemplo para crear una rama
git switch -c docs/3-enlace-guia

# Ejemplo para cambiar a una rama existente
git switch docs/3-enlace-guia
```

Ejecuta `git status` nuevamente. La primera línea debe mostrar el nombre de la rama que acabas de crear. Comienza a realizar tus modificaciones una vez que hayas confirmado que te encuentras en la rama correcta.

![crear-rama](./assets/images/creacion_rama.png)

## 5. Primera contribución

Como primera contribución, agregarás tus datos a la lista de miembros del equipo de trabajo.

1. Abre el archivo `README.md` en Visual Studio Code. También puedes abrirlo desde la terminal utilizando `nano README.md`. Si utilizas Nano, guarda los cambios con **Ctrl+O**, pulsa **Enter** para confirmar y sal del editor con **Ctrl+X**.

2. Agrega una nueva fila en la tabla del equipo de trabajo e ingresa tus datos.

![tabla_equipo](./assets/images/tabla_equipo.png)

3. Guarda los cambios y ejecuta `git diff -- README.md`. Las líneas añadidas estarán identificadas con el símbolo `+`. Comprueba que el archivo se encuentra en la raíz del repositorio utilizando `ls README.md`.

Una vez que hayas realizado este cambio, continúa en la sección **7. Guarda un commit y publica tu rama**.

## 6. Primera contribución con un paquete de ROS 2

### Reconoce qué vas a subir

| Término | En este proyecto |
| --- | --- |
| **Workspace** | Es la carpeta raíz `semantic-navigation`, desde la cual ejecutamos los comandos de `colcon`. |
| **Paquete** | Es la carpeta que contiene el código de un módulo dentro de `src/`. Su archivo `package.xml` identifica el paquete y declara sus dependencias. |
| **Nodo** | Es un programa que se ejecuta dentro de ROS 2. Por ejemplo, un nodo de percepción puede recibir una imagen y publicar una máscara. |
| **Tópico** | Es un canal de comunicación identificado por un nombre, a través del cual los nodos intercambian mensajes. |

### Prepara ROS 2 la primera vez

Recuerda que debes tener instalado **ROS 2 Jazzy en Ubuntu 24.04**.

Aquí puedes consultar la documentación correspondiente: [Instalación oficial de ROS 2 Jazzy en Ubuntu](https://docs.ros.org/en/jazzy/Installation/Ubuntu-Install-Debs.html).

Si todavía no tienes ROS 2, sigue las instrucciones de instalación oficial de Jazzy para Ubuntu e instala las herramientas de desarrollo (`ros-dev-tools`) que se indican en el apartado correspondiente.

Si es tu primera instalación, prepara `rosdep` utilizando los siguientes comandos. Esta herramienta permite gestionar las dependencias de los paquetes de ROS 2.

El comando `sudo rosdep init` se ejecuta una sola vez por instalación. Si aparece un mensaje indicando que ya está inicializado, continúa directamente con `rosdep update` utilizando tu usuario, sin `sudo`.

```bash
sudo rosdep init
rosdep update
```

### Incorpora un paquete a la rama del proyecto

Suponiendo que has estado desarrollando tu paquete en un workspace independiente al del proyecto, sigue los siguientes pasos:

1. Crea un issue para esta nueva tarea o comprueba si ya tienes uno asignado. Anota su número, ya que lo necesitarás para nombrar la nueva rama.

![creacion_issue_paquete](./assets/images/creacion_issue_paquete.png)

2. Asegúrate de estar en la rama `main`, actualízala y crea una nueva rama para este issue, siguiendo el procedimiento explicado en la sección 4.

![creacion_rama_paquete](./assets/images/creacion_rama_paquete.png)

3. Abre **otra terminal** para comenzar con un entorno limpio. Entra en el workspace del proyecto con `cd ~/AIROS/semantic-navigation` y ejecuta `git status`. El resultado debe indicar que te encuentras en tu rama de trabajo.

4. Busca el directorio que contiene el archivo `package.xml` de tu módulo. Por ejemplo, si desarrollaste el paquete en `~/mi_workspace/src/airos_perception`, esa será la carpeta que debes localizar. Sustituye esta ruta por la correspondiente a tu workspace.

5. Si el paquete ya existe en el repositorio de AIROS, realiza las modificaciones sobre esa copia. Si es un paquete nuevo, copia dentro del directorio `src/` del proyecto la carpeta que contiene el archivo `package.xml`. Puedes realizar este procedimiento utilizando el explorador de archivos.

6. Conserva el código, los archivos de compilación o instalación, las configuraciones y los archivos de lanzamiento que utiliza el paquete. Mantén fuera de los cambios la carpeta `.git` del proyecto de origen, las credenciales y los directorios generados automáticamente, como `build/`, `install/` y `log/`.

Agrega un archivo README al paquete que desarrollaste, en el que debes escribir los **comandos exactos** necesarios para ejecutarlo y probarlo.

Incluye la entrada necesaria para su funcionamiento, cómo obtenerla, las dependencias externas y el resultado que debe observar la persona encargada de revisar tu contribución.

Si otros módulos utilizan la salida de tu paquete, acuerda con sus desarrolladores el nombre de la interfaz, el tipo de mensaje y, cuando corresponda, los marcos de referencia, las unidades o la configuración de QoS.

Ejecuta los siguientes comandos desde `~/AIROS/semantic-navigation`. Sustituye `airos_perception` por el nombre que aparece en la etiqueta `<name>` de tu archivo `package.xml`.

Espera a que cada comando termine correctamente antes de ejecutar el siguiente.

```bash
source /opt/ros/jazzy/setup.bash
paquete=airos_perception
colcon list
rosdep install --from-paths src --ignore-src
colcon build --symlink-install --packages-up-to "$paquete"
source install/setup.bash
```

## 7. Guarda un commit y publica tu rama

Ejecuta `git status` y confirma que te encuentras en la rama correspondiente a tu issue. Después, selecciona con `git add` los archivos que forman parte de los cambios realizados para esa tarea.

Para el ejemplo del README:

```bash
git add README.md
git diff --staged
git commit -m "Agrega datos de miembro de equipo [nombre]"
```

Para el ejemplo del paquete de ROS 2, ajusta la ruta y el mensaje según la tarea que hayas realizado:

```bash
git add src/airos_perception/
git diff --staged
git commit -m "Agrega el paquete de percepción semántica"
```

Revisa el resultado de `git diff --staged` **antes** de ejecutar `git commit`.

`git add` selecciona los cambios que se incluirán en el commit. `git diff --staged` muestra los cambios seleccionados y `git commit` los guarda en el historial local del repositorio.

Si se abre la vista interactiva del diff, pulsa **q** para salir. Si seleccionaste un archivo por error, utiliza `git restore --staged` seguido de la ruta del archivo. Esto permite retirarlo de la selección sin eliminar las modificaciones que realizaste.

Si Git te solicita identificar al autor del commit, configura los siguientes datos dentro del repositorio y vuelve a ejecutar el comando del commit. Sustituye el nombre y el correo electrónico por los tuyos:

```bash
git config --local user.name "Tu nombre"
git config --local user.email "TU_CORREO"
```

Una vez guardado el commit, publica tu rama actual:

```bash
git branch --show-current
git push -u origin HEAD
```

El primer comando debe mostrar el nombre de tu rama de trabajo. El segundo publica la rama junto con sus commits en el repositorio remoto.

En este comando, `HEAD` hace referencia a la rama en la que te encuentras y `-u` establece el vínculo entre tu rama local y su correspondiente rama remota. Esto permitirá que, la próxima vez que necesites publicar cambios en esa rama, puedas utilizar directamente `git push`.

Si el push se completa correctamente, tu rama aparecerá en el selector de ramas de GitHub.

![push_paquete](./assets/images/push_paquete.png)

## 8. Abre un pull request en GitHub

1. Abre el repositorio en GitHub y pulsa **Compare & pull request** si aparece el aviso. Si no aparece, entra en **Pull requests → New pull request**.

![pull_request_options](./assets/images/pull_request_options.png)

2. En **base**, selecciona `main`, que es la rama que recibirá tus cambios. En **compare**, selecciona tu rama de trabajo, por ejemplo, `docs/12-enlace-guia` o `feat/27-percepcion-semantica`.

![base_compare](./assets/images/base_compare.png)

3. Revisa el diff antes de crear el PR. El diff muestra las diferencias entre tu rama de trabajo y la rama principal. Para el primer ejemplo, debes visualizar los cambios realizados en el README. Para el segundo ejemplo, debes visualizar los archivos de tu paquete y los demás cambios correspondientes a la tarea.

![github_diff](./assets/images/github_diff.png)

4. Escribe un título concreto que describa el cambio realizado. Por ejemplo, **Agrega el enlace a la guía de contribución**. Completa la descripción y pulsa **Create pull request**.

5. Una vez abierto el PR, utiliza la sección **Reviewers** para solicitar una revisión a un compañero. Si modificaste una interfaz de ROS 2, solicita la revisión a un integrante del módulo que utiliza esa interfaz.

![pullrequest_create](./assets/images/pullrequest_create.png)

**Descripción de ejemplo para el pull request del primer aporte al README**

```markdown
## Qué cambia
Ejemplo: Agregué mis datos a la tabla de miembros del equipo
en el README principal.

## Cómo verificarlo
Ejemplo: Abre README.md en la vista previa de esta rama.
Comprueba que los datos de [nombre] aparezcan correctamente
en la tabla de miembros del equipo.

## Issue relacionado
Closes #12
```

La línea `Closes #12` vincula el pull request con el issue número 12 y permite cerrarlo automáticamente cuando el PR se integra en la rama principal. Sustituye ese número por el del issue correspondiente a tu tarea.

Para un paquete de ROS 2, conserva los mismos encabezados e incluye en la sección **Cómo verificarlo** la distribución de ROS 2 utilizada, el comando de compilación, el comando de arranque, la entrada de prueba y el resultado esperado.

Indica cuáles pruebas ejecutaste y cuáles quedan pendientes.

Utiliza `Closes #12` si el PR completa todo el trabajo descrito en el issue. Si solamente cubre una parte del trabajo, escribe `Relacionado con #12`.

[Vincular un PR con un issue](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue)

Recuerda verificar que el pull request esté vinculado al issue correspondiente. Si no lo está, puedes vincularlo manualmente.

![link_PR_issue](./assets/images/link_PR_issue.png)

**Si te toca revisar:**

Abre la sección **Files changed** y revisa el diff. Realiza las pruebas descritas por el autor para comprobar que los cambios funcionan correctamente.

Puedes dejar comentarios sobre una línea específica del código, indicando qué observaste y cómo se puede comprobar.

Por ejemplo: «Probé este comando y el nodo aparece, pero falta indicar dónde descargar la imagen de prueba».

![revisar_comentar](./assets/images/revisar_comentar.png)

Utiliza **Review changes** para dejar un comentario, solicitar cambios o aprobar la contribución cuando las pruebas y el contenido estén listos.

**Si eres el autor:**

Permanece en tu rama de trabajo, realiza las correcciones solicitadas y publica los nuevos cambios.

Por ejemplo, si el comentario recibido estaba relacionado con el enlace del README:

```bash
git status
git add README.md
git diff --staged
git commit -m "Corrige el enlace del README"
git push
```

El nuevo commit aparecerá automáticamente en el **mismo PR**, por lo que no necesitas crear otro pull request para publicar las correcciones.

Responde al comentario indicando qué corregiste y qué pruebas realizaste.

Una vez finalizado el proceso de revisión, la persona que tenga los permisos correspondientes podrá integrar el PR desde GitHub, siguiendo las reglas del repositorio.

Comprueba que el estado del PR aparezca como **Merged**, lo que indica que los cambios se han integrado correctamente.

Después, asegúrate de que tu directorio de trabajo esté limpio y actualiza tu copia local del proyecto:

```bash
git switch main
git pull --ff-only
```

Finalmente, asegúrate de que el issue correspondiente esté marcado como cerrado una vez que se haya completado el merge y se haya cumplido el trabajo descrito en la tarea. Si no se cerró automáticamente, ciérralo manualmente.

![issue_closed](./assets/images/issue_closed.png)