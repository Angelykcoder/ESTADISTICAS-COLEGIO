import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ==========================
# CARGAR DATOS
# ==========================

df = pd.read_csv("BDALUMNOS.csv", sep=";")

# Cambiar nombres de columnas
df.columns = df.columns.str.strip()

# Convertir a numérico
columnas = ["LIBRO", "UNIFORME", "NUEVO"]

for c in columnas:
    df[c] = pd.to_numeric(df[c], errors="coerce")

print(df.head())

# ==========================
# INFORMACIÓN GENERAL
# ==========================

print("\nTOTAL DE ESTUDIANTES")
print(len(df))

print("\nALUMNOS NUEVOS Y ANTIGUOS")

print(df["NUEVO"].value_counts())

# ==========================
# PORCENTAJE CON LIBRO
# ==========================

porcentaje_libro = df["LIBRO"].mean()*100

print(f"\nPorcentaje con libro: {porcentaje_libro:.2f}%")

# ==========================
# PORCENTAJE CON UNIFORME
# ==========================

porcentaje_uniforme = df["UNIFORME"].mean()*100

print(f"Porcentaje con uniforme: {porcentaje_uniforme:.2f}%")

# ==========================
# LIBRO POR TIPO DE ESTUDIANTE
# ==========================

libro_tipo = (
    df.groupby("NUEVO")["LIBRO"]
      .mean()*100
)

libro_tipo.index = ["Antiguos","Nuevos"]

print("\nPORCENTAJE CON LIBRO")
print(libro_tipo)

# ==========================
# UNIFORME POR TIPO DE ESTUDIANTE
# ==========================

uniforme_tipo = (
    df.groupby("NUEVO")["UNIFORME"]
      .mean()*100
)

uniforme_tipo.index = ["Antiguos","Nuevos"]

print("\nPORCENTAJE CON UNIFORME")
print(uniforme_tipo)

# ==========================
# TABLA RESUMEN
# ==========================

resumen = df.groupby("NUEVO").agg(
    Estudiantes=("ESTUDIANTE","count"),
    Con_libro=("LIBRO","sum"),
    Con_uniforme=("UNIFORME","sum")
)

resumen["% Libro"] = resumen["Con_libro"]/resumen["Estudiantes"]*100
resumen["% Uniforme"] = resumen["Con_uniforme"]/resumen["Estudiantes"]*100

resumen.index = ["Antiguos","Nuevos"]

print("\nRESUMEN")
print(resumen.round(2))

# ======================================================
#                 GRÁFICAS
# ======================================================

# --------- LIBRO ---------

plt.figure(figsize=(7,5))

plt.bar(libro_tipo.index,
        libro_tipo.values)

plt.ylabel("Porcentaje")

plt.title("Estudiantes con libro")

plt.ylim(0,100)

for i,v in enumerate(libro_tipo.values):
    plt.text(i,v+1,f"{v:.1f}%",ha="center")

plt.tight_layout()

plt.show()


# --------- UNIFORME ---------

plt.figure(figsize=(7,5))

plt.bar(uniforme_tipo.index,
        uniforme_tipo.values)

plt.ylabel("Porcentaje")

plt.title("Estudiantes con uniforme")

plt.ylim(0,100)

for i,v in enumerate(uniforme_tipo.values):
    plt.text(i,v+1,f"{v:.1f}%",ha="center")

plt.tight_layout()

plt.show()


# --------- LIBRO VS UNIFORME ---------

comparacion = pd.DataFrame({
    "Libro": libro_tipo,
    "Uniforme": uniforme_tipo
})

comparacion.plot(
    kind="bar",
    figsize=(8,5)
)

plt.ylabel("Porcentaje")

plt.title("Libro y Uniforme por tipo de estudiante")

plt.xticks(rotation=0)

plt.ylim(0,100)

plt.tight_layout()

plt.show()


# --------- NUEVOS VS ANTIGUOS ---------

df["Tipo"] = np.where(df["NUEVO"]==1,
                      "Nuevo",
                      "Antiguo")

conteo = df["Tipo"].value_counts()

plt.figure(figsize=(6,6))

plt.pie(
    conteo,
    labels=conteo.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Distribución de estudiantes")

plt.show()
