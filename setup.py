import os

print("Mod Template Populator")

modname = input("Mod Name: ")

with open('mod-template.sln', 'r') as file:
    data = file.read()
    data = data.replace('mod-template', modname)
with open('mod-template.sln', 'w') as file:
    file.write(data)
os.rename("mod-template.sln", modname + ".sln")
os.rename("mod-template.csproj", modname + ".csproj")

print("Replaced template names. This script will now self-destruct.")

os.remove('setup.py')