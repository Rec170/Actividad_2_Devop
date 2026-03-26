def verificar(password):

    if len(password) < 6:
        return "Débil"
    
    if any(c.isdigit() for c in password):
        return "Fuerte"
    else:
        return "Media"

passwords = ["pass123", "Admin@2024", "xyz", "CloudComputadora#99", "usuario2026", "Seguridad2024$", "qwerty"]

for i, password in enumerate(passwords, 1):
    nivel = verificar(password)
    print(f"{i}. {password:<25} - {nivel}")