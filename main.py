def son_turi(n):
    if n > 0:
        return "Musbat"
    elif n < 0:
        return "Manfiy"
    else:
        return "Nol"

print(son_turi(5))  # Musbat
print(son_turi(-3))  # Manfiy
print(son_turi(0))  # Nol
