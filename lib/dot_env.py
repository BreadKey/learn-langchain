import os

file = open(".env", "r")

for line in file:
    key, value = line.strip().split("=")
    os.environ[key] = value

file.close()