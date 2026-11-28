# Introducción a la Programación con Python 3 (Py101)

[![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Jupyter](https://img.shields.io/badge/Made%20with-Jupyter-orange?logo=jupyter&logoColor=white)](https://jupyter.org/try)
[![Dev Containers](https://img.shields.io/badge/Dev%20Containers-blue?logo=visualstudiocode&logoColor=white)](https://vscode.dev/redirect?url=vscode://ms-vscode-remote.remote-containers/cloneInVolume?url=https://github.com/PythonistaMX/py101)
[![Código: MIT](https://img.shields.io/badge/C%C3%B3digo-MIT-yellow.svg)](LICENSE) [![Contenido: CC BY 4.0](https://img.shields.io/badge/Contenido-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/deed.es)
[![Open in Codespaces](https://github.com/codespaces/badge.svg)](https://github.com/codespaces/new?hide_repo_select=true&ref=main&repo=152273296)

> Estado: ✅ Curso Activo | Nivel: Básico

Este repositorio contiene el material oficial del curso **Py101**, enfocado en los fundamentos del lenguaje de programación Python 3. Está diseñado como punto de partida para iniciarse en la programación con Python y avanzar, de manera progresiva, desde la sintaxis básica hasta la organización, distribución y aislamiento de proyectos sencillos.

Dentro de la arquitectura curricular de la serie **py1xx**, este curso funciona como la puerta de entrada al tronco común: primero se estudian los fundamentos del lenguaje, después el diseño orientado a objetos y, más adelante, el uso práctico de la biblioteca estándar, la algoritmia y las nociones básicas de concurrencia, paralelismo y persistencia ligera.

## 🗺️ Ruta de Aprendizaje

Este curso forma parte de la serie **Fundamentos de Python (py1xx)**, la cual constituye el tronco común antes de las rutas de especialización **py2xx** y **py3xx**.

| Curso | Título | Estado |
| :---: | :--- | :--- |
| **py101** | **Introducción a Python 3** | **✅ Este curso** |
| **py111** | POO con Python 3 | Siguiente paso |
| **py121** | Biblioteca estándar de Python | Futuro |
| **py131** | Estructuras de Datos y Algoritmia con Python | Futuro |
| **py141** | Acceso a Datos con Python | Futuro |

Después del tronco común, la trayectoria puede continuar hacia:

* la serie **py2xx**, orientada a aplicaciones web, APIs y CI/CD;
* la serie **py3xx**, orientada a ingeniería de datos.

## 🚀 Acerca del Curso

Un programa diseñado para aprender las bases de la programación utilizando Python. Al completarlo serás capaz de:

*   Comprender la sintaxis y semántica básica de **Python 3**.
*   Utilizar **Jupyter Notebooks** como herramienta de desarrollo.
*   Dominar los **tipos de datos** básicos y colecciones (listas, tuplas, diccionarios).
*   Controlar el flujo del programa con **condicionales y ciclos**.
*   Modularizar código utilizando **funciones y módulos**.
*   Gestionar errores mediante **excepciones**.
*   Trabajar con **archivos**, **paquetes** y **módulos**.
*   Comprender nociones introductorias de **distribución de código**, **gestión de dependencias** y **entornos virtuales**.

Py101 no pretende agotar toda la formación en Python por sí mismo. Su función es establecer una base sólida y transferible sobre la cual puedan apoyarse los cursos posteriores de la serie py1xx y, más adelante, las rutas de especialización.

## 🎯 Perfil de Egreso

Al concluir Py101, la persona estudiante será capaz de:

*   leer y escribir programas básicos y medianos en Python con claridad sintáctica;
*   usar tipos de datos, colecciones, funciones, condicionales y ciclos para resolver problemas introductorios;
*   trabajar con archivos, módulos y paquetes sencillos;
*   interpretar errores comunes y aplicar estrategias básicas de corrección;
*   continuar con bases sólidas hacia los cursos posteriores del tronco común py1xx.

## 📅 Temario y Estructura

El contenido está dividido en cuadernos (notebooks) progresivos. La duración del curso es de **32 horas**, en 16 sesiones de 2 horas. El desglose por sesión está en la [guía del instructor](INSTRUCTOR_GUIDE.md).

### 🧾 Operación Docente

Para impartición con **GitHub Codespaces**, consulta la guía operativa docente:

* [Instructor Guide (Py101)](INSTRUCTOR_GUIDE.md)

### 📐 Políticas del Repositorio

* [Política Editorial](POLITICA_EDITORIAL.md)
* [Política de Versionado por Cohorte](POLITICA_VERSIONADO_COHORTE.md)

### 🧩 Ejercicios y soluciones

El repositorio sigue la misma organización que el resto de la serie **py1xx**:

* [img](img): imágenes utilizadas por los cuadernos.
* [ejercicios](ejercicios): hojas solo con los enunciados y una celda vacía para escribir la solución.
* [soluciones](soluciones): las mismas hojas con la solución comentada, precedida por una explicación.

Cada hoja de `ejercicios` tiene su hoja equivalente en `soluciones`. Los nombres siguen el patrón `NN_<tema>_ejercicios.ipynb` y `NN_<tema>_soluciones.ipynb`, donde `NN` es el número del primer cuaderno del curso que cubre la hoja:

| Hoja (`NN_<tema>`) | Cuadernos cubiertos | Ejercicios | Soluciones |
|---|---|---|---|
| `01_cuadernos_01-10` | 01 a 10 | [ejercicios](ejercicios/01_cuadernos_01-10_ejercicios.ipynb) | [soluciones](soluciones/01_cuadernos_01-10_soluciones.ipynb) |
| `05_complemento_cuadernos_05-09` | 05, 08 y 09 (complemento) | [ejercicios](ejercicios/05_complemento_cuadernos_05-09_ejercicios.ipynb) | [soluciones](soluciones/05_complemento_cuadernos_05-09_soluciones.ipynb) |
| `10_cuadernos_10-14` | 10 a 14 | [ejercicios](ejercicios/10_cuadernos_10-14_ejercicios.ipynb) | [soluciones](soluciones/10_cuadernos_10-14_soluciones.ipynb) |
| `12_complemento_cuadernos_12-15` | 12 a 15 (complemento) | [ejercicios](ejercicios/12_complemento_cuadernos_12-15_ejercicios.ipynb) | [soluciones](soluciones/12_complemento_cuadernos_12-15_soluciones.ipynb) |
| `15_cuaderno_15` | 15 | [ejercicios](ejercicios/15_cuaderno_15_ejercicios.ipynb) | [soluciones](soluciones/15_cuaderno_15_soluciones.ipynb) |
| `16_cuadernos_16-21` | 16 a 21 | [ejercicios](ejercicios/16_cuadernos_16-21_ejercicios.ipynb) | [soluciones](soluciones/16_cuadernos_16-21_soluciones.ipynb) |
| `22_cuadernos_22-23` | 22 y 23 | [ejercicios](ejercicios/22_cuadernos_22-23_ejercicios.ipynb) | [soluciones](soluciones/22_cuadernos_22-23_soluciones.ipynb) |
| `24_cuadernos_24-26` | 24 a 26 | [ejercicios](ejercicios/24_cuadernos_24-26_ejercicios.ipynb) | [soluciones](soluciones/24_cuadernos_24-26_soluciones.ipynb) |
| `27_cuadernos_27-31` | 27 a 31 | [ejercicios](ejercicios/27_cuadernos_27-31_ejercicios.ipynb) | [soluciones](soluciones/27_cuadernos_27-31_soluciones.ipynb) |

Los ejercicios nuevos indican su nivel de dificultad (básico, intermedio o avanzado) y, dentro de cada bloque, se ordenan de menor a mayor dificultad. Los ejercicios que crean archivos, módulos o entornos virtuales trabajan en una carpeta temporal que se elimina al terminar.

Su propósito no es sustituir el curso principal, sino servir como material de refuerzo después de las sesiones remotas en vivo, para practicar el reconocimiento de patrones, la lectura de código y la resolución de problemas breves.

### 📚 Contenidos

*   `01` - [Introducción a Python](01_introduccion.ipynb)
*   `02` - [IPython y Jupyter](02_ipython_y_jupyter.ipynb)
*   `03` - [Palabras reservadas y nombres](03_palabras_reservadas_y_nombres.ipynb)
*   `04` - [Introspección y ayuda](04_introspeccion_y_ayuda.ipynb)
*   `05` - [Expresiones y comentarios](05_expresiones_y_comentarios.ipynb)
*   `06` - [Tipos de datos](06_tipos_de_datos_en_python.ipynb)
*   `07` - [Conversión de tipos básicos](07_conversion_de_tipos_basicos.ipynb)
*   `08` - [Colecciones](08_colecciones_en_python.ipynb)
*   `09` - [Expresiones con operadores](09_expresiones_con_operadores.ipynb)
*   `10` - [Entrada y salida estándar](10_entrada_y_salida_estandar.ipynb)
*   `11` - [Declaraciones y bloques de código](11_declaraciones_y_bloques_de_codigo.ipynb)
*   `12` - [Condicionales](12_condicionales.ipynb)
*   `13` - [Ciclos e interrupciones de flujo](13_ciclos_e_interrupciones_de_flujo.ipynb)
*   `14` - [Iteraciones](14_iteraciones.ipynb)
*   `15` - [Funciones](15_funciones.ipynb)
*   `16` - [Tipos list y tuple](16_tipos_list_y_tuple.ipynb)
*   `17` - [Tipo str](17_tipo_str.ipynb)
*   `18` - [F-strings](18_f-strings.ipynb)
*   `19` - [Tipos bytes y bytearray](19_tipos_bytes_y_bytearray.ipynb)
*   `20` - [Tipo dict](20_tipo_dict.ipynb)
*   `21` - [Tipos set y frozenset](21_tipos_set_y_frozenset.ipynb)
*   `22` - [Bases de programación funcional](22_bases_de_programacion_funcional.ipynb)
*   `23` - [Coincidencia de patrones (match/case)](23_coincidencia_de_patrones.ipynb)
*   `24` - [Gestión de excepciones](24_gestion_de_excepciones.ipynb)
*   `25` - [Iteradores y generadores](25_iteradores_y_generadores.ipynb)
*   `26` - [Comprensiones y expresiones generadoras](26_completado_de_elementos.ipynb)
*   `27` - [Lectura y escritura de archivos](27_lectura_y_escritura_de_archivos.ipynb)
*   `28` - [Módulos y paquetes](28_modulos_paquetes.ipynb)
*   `29` - [Distribución de código](29_distribucion_de_codigo.ipynb)
*   `30` - [Gestión de paquetes](30_gestion_de_paquetes.ipynb)
*   `31` - [Entornos virtuales](31_entornos_virtuales.ipynb)

## 🛠️ Instalación y Uso

¡Olvídate de configurar entornos locales complejos! Este repositorio está configurado para **GitHub Codespaces** y para [contenedores de desarrollo](https://containers.dev/) de *Visual Studio Code*. No se usa una máquina virtual.

1.  Haz clic en el botón **"Code"** (verde) arriba a la derecha.
2.  Ve a la pestaña **"Codespaces"**.
3.  Haz clic en **"Create codespace on main"**.

El entorno se iniciará automáticamente con *Python* (según `.devcontainer/devcontainer.json`), las dependencias de `requirements.txt` y las extensiones de *Jupyter*. Abre los *notebooks* y ejecútalos en ese contenedor.

También puedes abrir el repositorio en *VS Code* y elegir **Reopen in Container**. *Jupyter* corre dentro del contenedor.

### Ejecución Local (Opcional)

Si prefieres trabajar en tu máquina:

1.  **Clonar el repositorio**
    ```bash
    git clone https://github.com/PythonistaMX/py101.git
    cd py101
    ```

2.  **Crear entorno virtual (Recomendado)**
    ```bash
    python3 -m venv venv
    source venv/bin/activate  # En Windows: venv\Scripts\activate
    python -m pip install -r requirements.txt
    ```

3.  **Iniciar Jupyter**
    ```bash
    # (Si hace falta, instala Jupyter con: python -m pip install jupyterlab)
    jupyter lab
    ```

## 📝 Licencia

Este material es desarrollado y mantenido por Pythonista®. Copyright &copy; 2017-2027 Pythonista®.

El repositorio usa una licencia dual:

*   **Contenido** (textos, explicaciones, enunciados, imágenes y demás material de los cuadernos): [Creative Commons Atribución 4.0 Internacional (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/deed.es). Es la licencia que indica el pie de cada cuaderno. Puedes compartir y adaptar el contenido, incluso con fines comerciales, dando el crédito apropiado, enlazando la licencia e indicando si hiciste cambios.
*   **Código** (archivos de código fuente, scripts y celdas de código de ejemplo): licencia **MIT**. Véase el archivo [LICENSE](LICENSE) para los términos completos.

---

<p align="center">&copy; Pythonista®. 2017-2027.</p>
