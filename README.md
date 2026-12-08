# Sistema de gestión y análisis de datos censales

Aplicación de consola en Python para registrar encuestados y encuestas, y analizar datos de población desde un archivo Excel. Proyecto académico del curso de Programación Orientada a Objetos (UPC).

## Qué hace

- Registra encuestas y encuestados con validación de datos: DNI de 8 dígitos sin duplicados, ID de encuesta de 5 dígitos, edad válida y opciones cerradas.
- Asigna encuestas a cada encuestado.
- Calcula indicadores: porcentaje por autopercepción étnica, población económicamente activa (PEA) y grupos de edad.
- Lee un Excel con pandas y genera gráficos con matplotlib:
  - Nivel de estudios en hombres (circular)
  - Mujeres por departamento (circular)
  - Evolución de PEA por sexo y año (líneas)
  - Población por sexo y grupos de edad (barras)

## Tecnologías

Python 3 · Programación orientada a objetos (clases, encapsulamiento, relaciones entre objetos) · pandas · matplotlib

## Cómo usarlo

```bash
pip install -r requirements.txt
python main.py
```

Elige una opción del menú. Los gráficos usan los datos de `datos/trabajo_censo.xlsx`.

## Estructura

```
main.py                  # Clases Encuestado, Encuesta y Manejador + menú
datos/trabajo_censo.xlsx # 99 registros de prueba
requirements.txt
```

## Nota sobre los datos

Los registros del Excel son **ficticios** y se crearon solo para probar el sistema. No corresponden a personas reales.

## Autor

Carlos Hidrogo · Estudiante de Ingeniería de Sistemas de Información, UPC
