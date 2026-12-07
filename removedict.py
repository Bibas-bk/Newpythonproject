car={
    "brand":"BMW",
    "model":"m4",
    "year":2024
}
car.pop("brand")
print(car)
car.update({'engine':"4cylinder"})
print(car)
car.popitem()
print(car)
del car["year"]
print(car)
car.clear()