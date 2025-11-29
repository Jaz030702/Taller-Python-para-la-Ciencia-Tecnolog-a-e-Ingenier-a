# Manual del Proyecto

## Introducción
Este documento complementa el contenido del repositorio del taller de Python.  
Aquí se explican los archivos, su función y cómo utilizar correctamente la estructura del proyecto.

---

## Estructura del Repositorio

```
ProyectoEstructurado/
│
├── src/                  # Código fuente del proyecto
│   ├── main.py           # Archivo principal que ejecuta el programa
│   └── funciones.py      # Funciones auxiliares
│
├── data/                 # Datos utilizados por el proyecto
│   ├── datos.csv         # Archivo CSV proporcionado
│   └── ejemplo.xlsx      # Archivo Excel de ejemplo
│
├── notebooks/
│   └── TallerPython_Lopez_Alavez_Gloria_Jazmin.ipynb      # Notebook original del taller de Python
│
├── docs/
│   └── manual.md         # Manual del proyecto (este documento)
│
├── requirements.txt       # Dependencias necesarias
├── README.md              # Información principal del proyecto
├── .gitignore             # Archivos ignorados por git
└── LICENSE                # Licencia del proyecto
```

---

## Uso del Proyecto

### 1. Instalar dependencias
Ejecuta:

```
pip install -r requirements.txt
```

### 2. Ejecutar el código principal

Dentro de la carpeta `src/`:

```
python main.py
```

### 3. Revisar el notebook
El notebook contiene las actividades del taller:

```
notebooks/taller.ipynb
```

---

## Descripción de Archivos Importantes

###  main.py
Ejecuta el programa principal. Importa funciones desde `funciones.py`.

###  funciones.py
Contiene funciones auxiliares — en este caso, una función básica de saludo.

###  datos.csv
Archivo original proporcionado por el usuario. Puede ser utilizado para pruebas u operaciones con pandas.

###  ejemplo.xlsx
Archivo Excel de ejemplo generado automáticamente.

###  taller.ipynb
Notebook del taller donde se realizaron ejercicios de variables, entrada de datos, operaciones, estructuras y uso de librerías.

---

## Créditos
Proyecto elaborado a partir del taller de Python.  
Incluye contenidos básicos de programación y manejo de datos.

---

## Tecnologías usadas
- Python 3
- Jupyter Notebook
- NumPy
- Pandas
- Matplotlib
