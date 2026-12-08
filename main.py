"""Sistema de gestión y análisis de datos censales.

Registra encuestados y encuestas desde consola y genera indicadores y
gráficos a partir de un archivo Excel de prueba (datos/trabajo_censo.xlsx).
"""
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt

RUTA_EXCEL = Path(__file__).parent / "datos" / "trabajo_censo.xlsx"


class Encuestado:
    def __init__(self, dni, departamento, sexo, edad, auto_percep_etn, cat_ocup, s_n_pea, condicional, nivel_estudio):
        self.__dni = dni
        self.__departamento = departamento
        self.__sexo = sexo
        self.__edad = edad
        self.__auto_percep_etn = auto_percep_etn
        self.__cat_ocup = cat_ocup
        self.__s_n_pea = s_n_pea
        self.__condicional = condicional
        self.__nivel_estudio = nivel_estudio
        self.__list_encuestas = []

    def agregar_encuestas(self, obj_encuesta):
        self.__list_encuestas.append(obj_encuesta)

    def get_nivel_estudio(self):
        return self.__nivel_estudio

    def get_auto_percep_etn(self):
        return self.__auto_percep_etn

    def get_s_n_pea(self):
        return self.__s_n_pea

    def get_edad(self):
        return self.__edad

    def get_dni(self):
        return self.__dni

    def mostrar_info(self):
        print(f"""
    DNI: {self.__dni}
    Departamento: {self.__departamento}
    Sexo: {self.__sexo}
    Edad: {self.__edad}
    Autopercepción étnica: {self.__auto_percep_etn}
    Categoría de ocupación: {self.__cat_ocup}
    PEA: {self.__s_n_pea}
    Condición: {self.__condicional}
    Nivel de estudio: {self.__nivel_estudio}
    Encuestas asignadas:""")
        for encuesta in self.__list_encuestas:
            print("     ", encuesta)


class Encuesta:
    def __init__(self, id_encuesta, tipo):
        self.__id = id_encuesta
        self.__tipo = tipo

    def get_id(self):
        return self.__id

    def __str__(self):
        return f"ID de la encuesta: {self.__id}  Tipo de la encuesta: {self.__tipo}"


class Manejador:
    def __init__(self):
        self.__list_encuestados = []
        self.__list_encuestas = []
        self.__excel = None

    def cargar_excel(self, mostrar=True):
        self.__excel = pd.read_excel(RUTA_EXCEL)
        if mostrar:
            print("Excel cargado correctamente.")
            print(self.__excel)

    def __datos(self):
        if self.__excel is None:
            self.cargar_excel(mostrar=False)
        return self.__excel

    def agregar_encuesta(self):
        while True:
            id_encuesta = input("Ingrese el ID de la encuesta (5 dígitos, ejemplo: 12345): ")
            if not (id_encuesta.isdigit() and len(id_encuesta) == 5):
                print("El ID debe tener exactamente 5 dígitos.")
                continue
            if any(e.get_id() == id_encuesta for e in self.__list_encuestas):
                print("Este ID ya está registrado.")
                continue
            break
        tipo = input("Ingrese el tipo de encuesta: ")
        self.__list_encuestas.append(Encuesta(id_encuesta, tipo))
        print("Encuesta agregada correctamente.")

    def agregar_encuestado(self):
        while True:
            dni = input("Ingrese DNI: ")
            if not (dni.isdigit() and len(dni) == 8):
                print("El DNI debe tener exactamente 8 dígitos.")
                continue
            if any(e.get_dni() == dni for e in self.__list_encuestados):
                print("Este DNI ya está registrado.")
                continue
            break

        departamento = input("Ingrese departamento de residencia: ")
        while True:
            sexo = input("Ingrese el sexo (H: Hombre / M: Mujer): ").upper()
            if sexo in ("H", "M"):
                break
            print("El sexo debe ser H o M.")

        while True:
            try:
                edad = int(input("Ingrese la edad: "))
                if 1 <= edad <= 99:
                    break
                print("La edad debe estar entre 1 y 99.")
            except ValueError:
                print("La edad debe ser un número.")

        auto_percep_etn = input("Ingrese la autopercepción étnica (Afrodescendiente/Origen nativo/Blanco/Mestizo/Otro): ").upper()
        cat_ocup = input("Ingrese la categoría de ocupación (Independiente/Dependiente/Trabajador del hogar/Negocio familiar): ")
        while True:
            s_n_pea = input("¿Pertenece a la PEA? (S: sí / N: no): ").upper()
            if s_n_pea in ("S", "N"):
                break
            print("Responda S o N.")

        if s_n_pea == "S":
            condicional = input("Elija (Ocupado/Desempleado): ").upper()
        else:
            condicional = input("Elija (Estudiante/Ama de casa/Jubilado/Enfermo/Discapacitado): ").upper()
        nivel_estudio = input("Ingrese el nivel (Sin estudio/Inicial/Primaria/Secundaria/Superior no univ/Superior univ): ").upper()

        self.__list_encuestados.append(
            Encuestado(dni, departamento, sexo, edad, auto_percep_etn, cat_ocup, s_n_pea, condicional, nivel_estudio)
        )
        print("Encuestado agregado correctamente.")

    def asignar_encuesta_a_encuestado(self):
        id_encuesta = input("Ingrese el ID de la encuesta: ")
        dni = input("Ingrese el DNI del encuestado: ")
        encuesta = next((e for e in self.__list_encuestas if e.get_id() == id_encuesta), None)
        if encuesta is None:
            print("No se encontró la encuesta.")
            return
        encuestado = next((e for e in self.__list_encuestados if e.get_dni() == dni), None)
        if encuestado is None:
            print("No se encontró al encuestado.")
            return
        encuestado.agregar_encuestas(encuesta)
        print("Encuesta asignada correctamente.")

    def mostrar_encuestados(self):
        nivel = input("Ingrese el nivel de estudio o la palabra 'TODOS': ").upper()
        for encuestado in self.__list_encuestados:
            if nivel == "TODOS" or encuestado.get_nivel_estudio() == nivel:
                encuestado.mostrar_info()

    def porcentaje_autopercepcion(self):
        total = len(self.__list_encuestados)
        if total == 0:
            print("Aún no hay encuestados registrados.")
            return
        for grupo in ("AFRODESCENDIENTE", "ORIGEN NATIVO", "BLANCO", "MESTIZO", "OTRO"):
            cantidad = sum(1 for e in self.__list_encuestados if e.get_auto_percep_etn() == grupo)
            print(f"{grupo.capitalize()}: {cantidad / total * 100:.1f}%")

    def cantidad_pea(self):
        pea = sum(1 for e in self.__list_encuestados if e.get_s_n_pea() == "S")
        no_pea = sum(1 for e in self.__list_encuestados if e.get_s_n_pea() == "N")
        print(f"Encuestados PEA: {pea}")
        print(f"Encuestados NO PEA: {no_pea}")

    def grupos_de_edad(self):
        grupos = {"Niños (1-12)": 0, "Adolescentes (13-17)": 0, "Adultos (18-40)": 0, "Adultos mayores (41-99)": 0}
        for e in self.__list_encuestados:
            edad = e.get_edad()
            if edad <= 12:
                grupos["Niños (1-12)"] += 1
            elif edad <= 17:
                grupos["Adolescentes (13-17)"] += 1
            elif edad <= 40:
                grupos["Adultos (18-40)"] += 1
            else:
                grupos["Adultos mayores (41-99)"] += 1
        for nombre, cantidad in grupos.items():
            print(f"{nombre}: {cantidad}")

    def grafico_nivel_estudios(self):
        df = self.__datos()
        niveles = df[df["Sexo"] == "M"]["NivelEstudio"].value_counts()
        plt.pie(niveles, labels=niveles.index, autopct="%1.1f%%", startangle=90)
        plt.axis("equal")
        plt.title("Nivel de estudio - Hombres")
        plt.show()

    def grafico_mujeres_departamento(self):
        df = self.__datos()
        conteo = df[df["Sexo"] == "F"]["Departamento"].value_counts()
        plt.figure(figsize=(8, 8))
        plt.pie(conteo, labels=conteo.index, autopct="%1.1f%%", startangle=90)
        plt.title("Distribución de mujeres por departamento")
        plt.axis("equal")
        plt.tight_layout()
        plt.show()

    def grafico_pea_sexo_anio(self):
        df = self.__datos()
        filtrado = df[df["Ultimos 5 años"] >= 2020].copy()
        filtrado["Grupo"] = filtrado["Sexo"] + " - " + filtrado["TipoPEA"]
        conteo = filtrado.groupby(["Ultimos 5 años", "Grupo"]).size().unstack(fill_value=0)
        plt.figure(figsize=(10, 6))
        for grupo in conteo.columns:
            plt.plot(conteo.index, conteo[grupo], marker="o", label=grupo)
        plt.title("Evolución de PEA / No PEA por sexo (desde 2020)")
        plt.xlabel("Año")
        plt.ylabel("Cantidad de personas")
        plt.legend()
        plt.grid(True)
        plt.tight_layout()
        plt.show()

    def grafico_sexo_edad(self):
        df = self.__datos()
        categorias = ["Total", "Hombres", "Mujeres", "Edad 14-30", "Edad 31-44", "Edad 45+"]
        poblacion = [
            df["Edad"].count(),
            (df["Sexo"] == "M").sum(),
            (df["Sexo"] == "F").sum(),
            df["Edad"].between(14, 30).sum(),
            df["Edad"].between(31, 44).sum(),
            (df["Edad"] >= 45).sum(),
        ]
        plt.bar(categorias, poblacion)
        plt.xticks(rotation=30)
        plt.title("Población por sexo y grupos de edad (2020-2025)")
        plt.ylabel("Población")
        plt.tight_layout()
        plt.show()


def menu():
    print("""
1. Agregar encuesta
2. Agregar encuestado
3. Asignar encuesta a encuestado
4. Mostrar encuestados por nivel de estudio (o TODOS)
5. Porcentaje de encuestados por autopercepción étnica
6. Cantidad de encuestados PEA / NO PEA
7. Encuestados por grupos de edad
8. Cargar y mostrar el Excel
9. Gráfico: nivel de estudios en hombres
10. Gráfico: mujeres por departamento
11. Gráfico: PEA por sexo y año
12. Gráfico: población por sexo y grupos de edad
13. Salir""")
    try:
        return int(input("Ingrese opción: "))
    except ValueError:
        return 0


def main():
    manejador = Manejador()
    acciones = {
        1: manejador.agregar_encuesta,
        2: manejador.agregar_encuestado,
        3: manejador.asignar_encuesta_a_encuestado,
        4: manejador.mostrar_encuestados,
        5: manejador.porcentaje_autopercepcion,
        6: manejador.cantidad_pea,
        7: manejador.grupos_de_edad,
        8: manejador.cargar_excel,
        9: manejador.grafico_nivel_estudios,
        10: manejador.grafico_mujeres_departamento,
        11: manejador.grafico_pea_sexo_anio,
        12: manejador.grafico_sexo_edad,
    }
    while True:
        opcion = menu()
        if opcion == 13:
            break
        accion = acciones.get(opcion)
        if accion:
            accion()
        else:
            print("Opción inválida.")


if __name__ == "__main__":
    main()
