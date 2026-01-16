from faker import Faker

fake = Faker("es_MX")
registros = []

print("\n Generando los 50 registros ficticios \n")

for i in range(1, 51):  # akitan los 50 registros c:
    perfil = fake.simple_profile()

    correo_gmail = fake.user_name() + "@gmail.com"

    registro = {
        "id": i,
        "nombre": fake.name(),
        "correo": correo_gmail,
        "direccion": fake.address().replace("\n", ", "),
        "usuario": perfil["username"],
    }

    registros.append(registro)

    # mostrar  cada registro
    print(f"Registro {i}")
    print(f"Nombre    : {registro['nombre']}")
    print(f"Correo    : {registro['correo']}")
    print(f"Dirección : {registro['direccion']}")
    print(f"Usuario   : {registro['usuario']}")
    print("-" * 40)

print(f"\n Total generado: {len(registros)} registros\n")
