letter="hey my name is {1} and i am from {0}"
country="India"
name="Niharika"

# print(letter.format(name,country))
# print(letter.format(country,name))  this is wrong hey my name is India and i am from Niharika to avoud this
print(letter.format(country,name)) 

print(f"hey my name is {name} and i am from {country}")

txt="for only {price:.2f} dollars!"
print(txt.format(price=49.099999999))


print(f"hey my name is {{name}} and i am from {{country}}")