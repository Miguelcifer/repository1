
import pandas as pd
import figuras
df= pd.read_csv("figuras.csv")
print("archivo leido")
for index, row in df.interrows():
	if row.FIGURA=='r':
		area, perimetro= figuras.rectangulo(row.MEDIDA1, row.MEDIDA2)
		print(f"Fila {index}: FIGURA={row['FIGURA']}, MEDIDA1={row[MEDIDA1']}, MEDIDA2=row['MEDIDA2']}")
	elif row.FIGURA=='t':
		area, perimetro= figuras.triangulo(row.MEDIDA1, row.MEDIDA2)
		print(f"Fila {index}: FIGURA={row['FIGURA']}, MEDIDA1={row[MEDIDA1']}, MEDIDA2=row['MEDIDA2']}")
	else:
		area, perimetro=figuras.circulo(row.MEDIDA1)
		print(f"Fila {index}: FIGURA={row['FIGURA']}, MEDIDA1={row[MEDIDA1']}, MEDIDA2=row['MEDIDA2']}")


