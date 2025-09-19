
import pandas as pd     #pip install pandas
import figuras

df = pd.read_csv("figuras.csv")
print("El archivo ha sido leido")

for index, row in df.iterrows():
    figura = row.FIGURA
    medida1, medida2 = row.MEDIDA1, row.MEDIDA2
    if figura == 'c':
        area, perimetro = figuras.circulo(medida1)
    elif figura == 'r':
        area, perimetro = figuras.rectangulo(medida1, medida2)
    else:
        area, perimetro = figuras.triangulo(medida1, medida2)
    print(f"{index}: El área del {figura=='c' and "círculo" or figura=="r" and "rectángulo" or "triángulo"} es {round(area, 3)} y su perímetro es {round(perimetro, 3)}")
