# Laboratorio de Teoría de la Computación

Este repositorio contiene la solución a los dos problemas del laboratorio:

* **Branch `Problema_1`**: Implementación de conversión de expresiones regulares a árboles sintácticos.
* **Branch `problema2`**: Resolución del autómata con transiciones ε usando el Lema de Arden (PDF con procedimiento detallado).

---

## Estructura de ramas (branches)

* **`Problema_1`**

  * Código y datos para el **Problema 1**.
  * Archivo principal: `regex_tree.py`.
  * Datos de entrada: `expresiones.txt`.
  * Salida: imágenes `tree_1.png` … `tree_4.png` que muestran los árboles sintácticos.

* **`problem2`**

  * Resolución del **Problema 2** (Lema de Arden).
  * Documento con todo el procedimiento: `lab_3 (1).pdf`.

---

## Branch `Problema_1`: Árboles sintácticos de expresiones regulares

### Dependencias

* Python 3.x
* Paquetes Python:

  ```bash
  pip install matplotlib
  ```

### Archivos clave

* `regex_tree.py`
  Script que:

  1. Simplifica extensiones `+` y `?`.
  2. Inserta operador de concatenación `.`.
  3. Convierte infix a postfix (Shunting Yard).
  4. Construye el árbol sintáctico.
  5. Dibuja y guarda cada árbol como PNG usando Matplotlib.

* `expresiones.txt`
  Lista de expresiones regulares a procesar (una por línea):

  ```text
  (a*|b*)+
  ((ε|a)|b*)*
  (a|b)*abb(a|b)*
  0?(1?)?0*
  ```

### Ejecución

1. Clona el repositorio y cambia a la rama:

   ```bash
   git checkout Problema_1
   ```
2. Instala dependencias:

   ```bash
   pip install matplotlib
   ```
3. Ejecuta el script:

   ```bash
   python regex_tree.py expresiones.txt
   ```
4. Resultado:

   * **Consola**: pasos de simplificación, postfix y ubicación de archivos.
   * **Imágenes**: `tree_1.png`, `tree_2.png`, `tree_3.png`, `tree_4.png`.

---

## Branch `problema2`: Lema de Arden para autómata

### Archivo de resolución

* **`lab_3 (1).pdf`**
  Documento que contiene:

  1. Definición de variables **R<sub>i</sub>** para cada estado *q<sub>i</sub>*.
  2. Ecuaciones de la forma:
     $R_i = \sum a R_j \cup (ε \text{ si } q_i \text{ es final})$
  3. Aplicación iterativa del **Lema de Arden** (*R = A·R ∪ B → R = A\*·B*).
  4. Resolución por grupos de estados y ramas.
  5. Expresión final en el estado inicial *q0*:

     ```
     R0 = (ε | 0) (ε | 1) (ε | 0) ≡ 0?1?0?
     ```
  6. Lenguaje reconocido:

     ```
     L = {ε, 0, 1, 10, 00, 01, 010}
     ```

### Cómo ver la resolución

1. Cambia a la rama:

   ```bash
   git checkout problema2
   ```
2. Abre el PDF con tu lector favorito:

   ```bash
   open "lab_3 (1).pdf"   # macOS/Linux
   start "lab_3 (1).pdf"  # Windows
   ```

---

### Video de ejecución

Se grabó un video demostrando la ejecución del Problema_1, mostrando paso a paso la simplificación, conversión y generación de los árboles sintácticos. Puedes verlo aquí:
https://youtu.be/NmuXduAs3To

