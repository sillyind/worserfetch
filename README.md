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
if running from py file\
```bash
python listpackm.py```

if running from binary

```bash
chmod +x ./worserfetch```

# extra stuff
it makes files depending on what is it

specifically:

python version\
uptime\
amount of packages\

# note
the package function is designed only to work in pacman, however it can be adapted