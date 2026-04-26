import pandas as pd
import plotly.express as px
import dash
from dash import dcc, html

app=dash.Dash(__name__)
#filename, sep=",", encoding="utf-8", header=0,
df = pd.read_csv("Datos_Informes_2025 (1).csv")


df["Fecha_Contratacion"] = pd.to_datetime(df["Fecha_Contratacion"])
df["Año_Contratacion"] = df["Fecha_Contratacion"].dt.year
horas_prom = df.groupby("Año_Contratacion")["Horas_Trabajadas"].mean().reset_index()



# Calcular salario base promedio por país
salario_por_pais = df.groupby("Pais")["Salario_Base"].mean().reset_index()
# Gráfico de barras
fig_salariopais = px.bar(
    salario_por_pais,
    x="Pais",
    y="Salario_Base",
    title="Salario Base Promedio por País",
    color="Pais"
)
fig_salariopais.update_layout(
    xaxis_title="País",
    yaxis_title="Salario Base Promedio",
    xaxis_tickangle=45
)



df["Fecha_Contratacion"] = pd.to_datetime(df["Fecha_Contratacion"])
df["Año_Contratacion"] = df["Fecha_Contratacion"].dt.year
horas_prom = df.groupby("Año_Contratacion")["Horas_Trabajadas"].mean().reset_index()

fig_linea = px.line(
    horas_prom,
    x="Año_Contratacion",
    y="Horas_Trabajadas",
    title="Promedio de Horas Trabajadas por Año de Contratación",
    markers=True
)
fig_linea.update_layout(xaxis_title="Año de Contratación",
                  yaxis_title="Horas Promedio Trabajadas")


bonif_por_genero = df.groupby("Genero")["Bonificacion"].sum().reset_index()
fig_pastel = px.pie(
    bonif_por_genero,
    names="Genero",
    values="Bonificacion",
    title="Porcentaje de Bonificaciones por Género",
    color="Genero"
)
fig_pastel.update_traces(textinfo='percent+label')



promedios = df.groupby("Estatus_Laboral")["Salario_Base"].mean().sort_values()
fig_barras = px.bar(
    promedios,
    x=promedios.index,
    y=promedios.values,
    title="Salario Base Promedio por Estatus Laboral"
)


app.layout = html.Div([
    dcc.Graph(figure=fig_barras),
    dcc.Graph(figure=fig_pastel),
    dcc.Graph(figure=fig_salariopais),
    dcc.Graph(figure=fig_linea)
])

if __name__ == "__main__":
    app.run(debug=True)