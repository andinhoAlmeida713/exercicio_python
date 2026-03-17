#12. Faça um algoritmo que receba o raio de um círculo e exiba sua área (A = π × r²) e o seu volume (V = (4/3) × π × r³). Considere π = 3.14159. # type: ignore
                    


PI = 3.140000 
raio = float(imput("informeo raio do circulo"))
area = PI *(raio*raio)

# volume =3/4 * PI * raio*3 #forma1
# volume = 4/3 * PI * raio**3 #float2

volume = 4/3 *PI * pow (raio,3)
print(f"A area do circulo E {area:.2f} cm2")
print ( f"O valor do circulo E { volume:.2f}cm3")
