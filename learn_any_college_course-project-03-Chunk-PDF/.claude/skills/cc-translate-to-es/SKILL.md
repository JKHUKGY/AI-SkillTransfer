---
name: cc-translate-to-es
description: Traducir/reescribir archivos al español. Soporta PDF, Markdown, texto y otros formatos. Genera archivos -es.md en el mismo directorio. Use when user wants to translate documents to Spanish for easier reading.
argument-hint: "[file1 file2 ...] or leave empty to be prompted"
disable-model-invocation: true
---

# Traducir al Español (Translate to Spanish)

Traducir/reescribir archivos al español, generando versiones fáciles de leer.

## Modo de Uso

```
/cc-translate-to-es                     # Sin argumentos, preguntar al usuario
/cc-translate-to-es file1.pdf file2.md  # Traducir archivos específicos
```

## Flujo de Ejecución

### Paso 1: Determinar los archivos a traducir

**Si hay argumentos ($ARGUMENTS)**:
- Los argumentos son la lista de archivos a traducir
- Verificar que cada archivo exista

**Si no hay argumentos**:
- Usar la herramienta AskUserQuestion para preguntar al usuario:
  - Pregunta: "Por favor, ingrese la ruta del archivo o directorio a traducir"
  - Opciones pueden incluir: "Ingresar ruta de archivo", "Ingresar ruta de directorio", "Cancelar"
- Si es un directorio, escanear todos los archivos no españoles (excluyendo los que ya tienen sufijo -es.md)

### Paso 2: Traducir cada archivo

Para cada archivo:

1. **Leer el contenido del archivo fuente**
   - Usar la herramienta Read para leer el archivo
   - Los archivos PDF se analizan automáticamente como texto

2. **Generar el archivo Markdown traducido**
   - Ruta de salida: reemplazar la extensión del archivo fuente con `-es.md`
   - Ejemplo: `/path/to/document.pdf` → `/path/to/document-es.md`
   - Ejemplo: `/path/to/notes.txt` → `/path/to/notes-es.md`

3. **Reglas de traducción** (muy importante):

   **La esencia es "reescribir", no traducir palabra por palabra**:
   - Usar la lógica, expresiones y escenarios comunes del español
   - Mantener la estructura original por párrafos
   - El objetivo es facilitar la comprensión para lectores hispanohablantes

   **Conservar el contenido original**:
   - Todos los términos técnicos y profesionales mantener en inglés original
   - Títulos de Chapter, Section mantener en original (son anclas importantes)
   - Nombres de personas y lugares mantener en original
   - Código, fórmulas, nombres de variables mantener en original

   **Sobre ejemplos y escenarios**:
   - Si el original es un caso/ejercicio específico, conservar el escenario original, solo traducir la descripción
   - Solo las pequeñas metáforas (analogías para ayudar a entender) pueden reemplazarse con escenarios en español

   **Manejo de contenido no textual**:
   - Imágenes: usar `[Imagen: descripción]` o `[Image: description]` como marcador
   - Gráficos: usar `[Figura: descripción]` o `[Figure: description]` como marcador
   - Tablas: intentar reconstruir con tablas Markdown, usar marcadores para las complejas

4. **Formato de salida**:
   ```markdown
   # [Título original]

   [Contenido traducido al español...]

   ## [Título de sección original]

   [Contenido traducido al español...]

   [Imagen: descripción de la imagen original]

   [Contenido traducido continúa...]
   ```

### Paso 3: Reportar el estado de finalización

Al completar la traducción, reportar:
- Lista de archivos traducidos exitosamente y sus rutas de salida
- Si hubo fallos, explicar la razón

## Ejemplo

Entrada del usuario: `/cc-translate-to-es /path/to/lecture1.pdf /path/to/notes.md`

Ejecución:
1. Leer lecture1.pdf
2. Generar /path/to/lecture1-es.md (versión traducida al español)
3. Leer notes.md
4. Generar /path/to/notes-es.md (versión traducida al español)
5. Reportar finalización

---

**Iniciar ejecución**: $ARGUMENTS
