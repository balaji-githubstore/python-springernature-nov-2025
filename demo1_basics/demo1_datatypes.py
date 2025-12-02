import time

print("Hello Everyone")

time.sleep(2)
print("Welcome to the session")
time.sleep(2)
my_value = 45

print(my_value)

print(type(my_value))

a = 90.3
print(a)
print(type(a))

result = my_value + a
print(result)
print(type(result))

print(25 * "20")

radius = 10
# area of circle and print it
result = 3.14 * radius * radius
print("hello", "world", "how", "are", sep="*")
print("The result is", result, sep="=")

my_name = "Bala"
print(len(my_name))
print(type(my_name))
print(my_name)
print(type(my_name))

print(my_name[3])

print(my_name.upper())

numbers = [45, 85, 45.5, 44, 65]
print(numbers)
print(type(numbers))
print(numbers[1])

# changeable --> if collection need to be manipulated then go for list
colors = ["red", "green", "blue"]

colors.append("yellow")
print(colors)
colors.remove("red")
print(colors)

# fixed set of values
# immutable
signal = ("red", "green", "yellow")
print(signal)
print(type(signal))

print(signal[1])

check = True

print(3 > 2)

appium_cap = {
    "platformName": "Android 11",
    "platform": "Android 11",
    "deviceName": "oneplus",
    "apps": ["zomato", "bookmyshow", "maps"]
}

print(appium_cap)
print(type(appium_cap))

print(appium_cap["platformName"])
print(appium_cap["apps"])
print(appium_cap["apps"][0])
# print(appium_cap.values())
print(len(appium_cap['apps']))


print("My","name","bala")


radius = 20
result = 3.14 * radius * radius

print("the output is",radius)
print("the output is "+str(result))

radius = 30
result = 3.14 * radius * radius
print("the output is",radius)


radius = 40
result = 3.14 * radius * radius
print("the output is",radius)


colors = ["red", "green", "blue"]

print(type(colors))

# print("C:\Users\HI\.cache\selenium\chromedriver\win64\142.0.7444.175\chromedriver.exe")