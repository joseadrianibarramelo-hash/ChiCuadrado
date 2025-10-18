import pandas as pd
from tabulate import tabulate

archivo = r"C:\Users\ISC Adrian 3-B\Desktop\Simulacion U2"
datos = pd.read_excel(archivo, header=None)

datos.columns = ['CategoriaEdad', 'Genero']

datos['ClaveGrupo'] = datos['CategoriaEdad'].map({
    'Adultos mayores': 'AM',
    'Adultos': 'A',
    'Jóvenes': 'J'
})

tabla_base = pd.crosstab(
    
    index=datos['Genero'],
    columns=datos['ClaveGrupo'],
    values=datos['Genero'],
    aggfunc='count'
).reindex(index=['Comedia', 'Terror', 'Drama'], columns=['AM', 'A', 'J'], fill_value=0)

tabla_base.loc['Total'] = tabla_base.sum(axis=0)
tabla_base['Total'] = tabla_base.sum(axis=1)

print("\n Tabla base:")
print(tabulate(tabla_base, headers='keys', tablefmt='grid', showindex=True))

suma_por_fila = tabla_base.loc[['Comedia', 'Terror', 'Drama'], ['AM', 'A', 'J']].sum(axis=1)
suma_por_columna = tabla_base.loc[['Comedia', 'Terror', 'Drama'], ['AM', 'A', 'J']].sum(axis=0)
total_general = suma_por_fila.sum()

tabla_esperada = tabla_base.astype(float)

for genero in ['Comedia', 'Terror', 'Drama']:
    for grupo in ['AM', 'A', 'J']:
        tabla_esperada.loc[genero, grupo] = (suma_por_fila[genero] * suma_por_columna[grupo]) / total_general

tabla_esperada.loc['Total', ['AM', 'A', 'J']] = tabla_esperada.loc[['Comedia', 'Terror', 'Drama'], ['AM', 'A', 'J']].sum(axis=0)
tabla_esperada['Total'] = tabla_esperada.loc[['Comedia', 'Terror', 'Drama'], ['AM', 'A', 'J']].sum(axis=1)
tabla_esperada.loc['Total', 'Total'] = tabla_esperada.loc['Total', ['AM', 'A', 'J']].sum()
tabla_esperada = tabla_esperada.round(2)

print("\n Tabla esperada:")
print(tabulate(tabla_esperada, headers='keys', tablefmt='grid', showindex=True))

pd.options.display.float_format = '{:.2f}'.format

observado = tabla_base[['AM', 'A', 'J']].astype(float)
esperado = tabla_esperada[['AM', 'A', 'J']].astype(float)

tabla_final = ((observado * esperado) ** 2) / esperado

tabla_final.loc['Total', ['AM', 'A', 'J']] = tabla_final.loc[['Comedia', 'Terror', 'Drama'], ['AM', 'A', 'J']].sum(axis=0)
tabla_final['Total'] = tabla_final.loc[['Comedia', 'Terror', 'Drama'], ['AM', 'A', 'J']].sum(axis=1)
tabla_final.loc['Total', 'Total'] = tabla_final.loc['Total', ['AM', 'A', 'J']].sum()
tabla_final = tabla_final.round(2)

print("\n Tabla final:")
print(tabulate(tabla_final, headers='keys', tablefmt='grid', showindex=True, floatfmt=".2f"))
3
with pd.ExcelWriter('Resultados_Tablas.xlsx', engine='openpyxl') as writer:
    tabla_base.to_excel(writer, sheet_name='Resultados', startrow=0, startcol=0)
    tabla_esperada.to_excel(writer, sheet_name='Resultados', startrow=tabla_base.shape[0] + 3, startcol=0)
    tabla_final.to_excel(writer, sheet_name='Resultados', startrow=tabla_base.shape[0] + tabla_esperada.shape[0] + 6, startcol=0)