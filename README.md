# worserfetch
fastfetch but python and overall worse

a silly little system information tool written in Python.

## features
- hostname detection
- kernel version
- installed pacman packages
- python version
- system uptime
- ram usage
- cpu model
- gpu model

## requirements
- Linux
- Python 3 (if running from source)
- pacman
- pciutils
- procps-ng

## usage

**if running from a Python file:**

```bash
python listpackm.py
```

**if running from a binary:**

```bash
chmod +x ./worserfetch
./worserfetch
```

## extra stuff

the program creates `.txt` files to store certain information, specifically:

- Python version
- system uptime
- installed package count

## note

the package counter currently supports pacman only. however, it can be adapted to support other package managers.
