# librearies (dont worry, all of these are built-in on python)

import subprocess
import socket
import shlex


print("nully's system monitor (worser python edition)") #epik cool title 2018 MLG shwarma edition
print()

#hostname

hostname = socket.gethostname() # gets the hostname (if you could'nt tell)
print('hostname:', hostname) # do i have to explain what this does


#kernel
kernel = subprocess.run(
    ["uname", "-r"],
    capture_output=True,
    text=True
)

print("kernel:", kernel.stdout.strip())

# package count (pacman)

result = subprocess.run(
    ["pacman", "-Q"],
    capture_output=True,
    text=True
)


with open("packages.txt", "w") as file:
    file.write(result.stdout)   # writes the amount of packages onto a file


with open("packages.txt", 'r') as fp:
    packages = sum(1 for line in fp)   # gets... retrives... idk YANKS (yea that the right way of saying it YANKS) the result from the file and turns it onto a variable
    print("packages:", packages, '(pacman)') # prints the result alongside some text


# python version

result = subprocess.run(
    ["python", "-V"],
    capture_output=True,
    text=True
)


pyversion = result.stdout.replace("Python", "").strip()

with open("pyversion.txt", "w") as file:
    file.write(pyversion)   # writes the python version to a file

print("python:", pyversion)

# uptime

result = subprocess.run(
    ["uptime", "-p"],
    capture_output=True,
    text=True
)


uptime = result.stdout.replace("up", "").strip()

with open("uptime.txt", "w") as file:
    file.write(uptime)   # writes the uptime to a file

print("uptime:", uptime)


# dedotaed wam

result = subprocess.run(
    ["free", "-h"],
    capture_output=True,
    text=True
)

wam = result.stdout.splitlines()[1:]

for line in wam:
    if "Swap" not in line:
        total_ram, used_ram = line.split()[1:3]

print("ram:", used_ram,"/",total_ram)

# cpu

with open("/proc/cpuinfo", "r") as file:
    for line in file:
        if "model name" in line:
            cpum = line.split(":", 1)[1].strip()
            break

with open("cpu.txt", "w") as file:
    file.write(cpum)

print("cpu:", cpum)


# gpu


# gpu

import shlex

result = subprocess.run(
    ["lspci", "-mm"],
    capture_output=True,
    text=True
)

for line in result.stdout.splitlines():
    if "VGA compatible controller" in line:
        parts = shlex.split(line)
        gpu = parts[3]
        break

print("gpu:", gpu)
