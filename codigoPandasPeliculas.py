import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("peliculas_entrada.csv")

df_nuevo = df[["titulo", "genero", "calificacion"]].copy()

df_nuevo["clasica"] = df["anio"] < 1995

apreciacion = []
for nota in df_nuevo["calificacion"]:
    if nota > 8.5:
        apreciacion.append("Excelente")
    elif nota >= 7.0:
        apreciacion.append("Buena")
    elif nota >= 5.0:
        apreciacion.append("Regular")
    elif nota >= 3.0:
        apreciacion.append("Mala")
    else:
        apreciacion.append("Pesima")

df_nuevo["Apreciacion"] = apreciacion

df_nuevo.to_csv("peliculas_procesadas.csv", index=False)

promedio_genero = df_nuevo.groupby("genero")["calificacion"].mean()

plt.bar(promedio_genero.index, promedio_genero.values, color="#b39ddb")
plt.title("Promedio de calificacion por genero")
plt.xlabel("Genero")
plt.ylabel("Promedio de calificacion")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("generosCalificaciones.png")
plt.show()

cantidad_genero = df_nuevo.groupby("genero")["titulo"].count()

plt.bar(cantidad_genero.index, cantidad_genero.values, color="#81c784")
plt.title("Cantidad de peliculas por genero")
plt.xlabel("Genero")
plt.ylabel("Cantidad de peliculas")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("generosCantidad.png")
plt.show()
