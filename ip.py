import os
import time
import random

pr = print
osys = os.system
# Standard Colors
r  = "\033[31m"    # Red
g  = "\033[32m"    # Green
y  = "\033[33m"    # Yellow
b  = "\033[34m"    # Blue
m  = "\033[35m"    # Magenta
c  = "\033[36m"    # Cyan
w  = "\033[37m"    # White
gr = "\033[90m"    # Grey

# Light / Bright Colors
lr  = "\033[91m"   # Light Red
lg  = "\033[92m"   # Light Green
ly  = "\033[93m"   # Light Yellow
lb  = "\033[94m"   # Light Blue
lm  = "\033[95m"   # Light Magenta
lc  = "\033[96m"   # Light Cyan
lw  = "\033[97m"   # Bright White

# Bold Colors
br  = "\033[1;31m" # Bold Red
bg  = "\033[1;32m" # Bold Green
by  = "\033[1;33m" # Bold Yellow
bb  = "\033[1;34m" # Bold Blue
bm  = "\033[1;35m" # Bold Magenta
bc  = "\033[1;36m" # Bold Cyan

# Formatting
rs  = "\033[0m"    # Reset (VERY IMPORTANT: Stops color bleeding)
it  = "\033[3m"    # Italic
un  = "\033[4m"    # Underline

banner = f"""{bc}
=============================================================================
  _____ _____    _____  ______ _______ ______ _____ _______ ____  _____  
 |_   _|  __ \  |  __ \|  ____|__   __|  ____/ ____|__   __/ __ \|  __ \ 
   | | | |__) | | |  | | |__     | |  | |__ | |       | | | |  | | |__) |
   | | |  ___/  | |  | |  __|    | |  |  __|| |       | | | |  | |  _  / 
  _| |_| |      | |__| | |____   | |  | |___| |____   | | | |__| | | \ \ 
 |_____|_|      |_____/|______|  |_|  |______\_____|  |_|  \____/|_|  \_\

                          Virtual Environment v1.0.0
=============================================================================={rs}"""

def ip():
    return f"{random.randint(1,255)}.{random.randint(0,255)}.{random.randint(0,255)}.{random.randint(0,255)}"
def aws():
    num = random.randint(2, 64)
    return f"AWS-DATACENTER-{num}"

def gce():
    num = random.randint(2, 76)
    return f"GCE-DATACENTER-{num}"

def azure():
    num = random.randint(2, 64)
    return f"AZURE-DATACENTER-{num}"

def ovh():
    num = random.randint(2, 64)
    return f"OVH-DATACENTER-{num}"

osys("clear")
pr(f"{y}CONNECTING TO SYSTEM {rs}[{g}##{rs}] 4.6%]")
time.sleep(0.25)

osys("clear")
pr(f"{ly}CONNECTING TO SYSTEM{rs} [{g}###{rs}] 7.4%]")
time.sleep(0.25)

osys("clear")
pr(f"{ly}CONNECTING TO SYSTEM {rs} [{g}#####{rs}] 12.8%]")
time.sleep(0.25)

osys("clear")
pr(f"{ly}CONNECTING TO SYSTEM {rs}[{g}########{rs}] 18.9%]")
time.sleep(0.25)

osys("clear")
pr(f"{ly}CONNECTING TO SYSTEM{rs} [{g}##########{rs}] 27.2%]")
time.sleep(0.25)

osys("clear")
pr(f"{ly}CONNECTING TO SYSTEM{rs} [{g}###########{rs}] 39.9%]")
time.sleep(0.25)

osys("clear")
pr(f"{ly}CONNECTING TO SYSTEM {rs}[{g}############{rs}] 48.0%]")
time.sleep(0.25)

osys("clear")
pr(f"{ly}CONNECTING TO SYSTEM {rs}[{g}#############{rs}] 65.4%]")
time.sleep(0.25)

osys("clear")
pr(f"{ly}CONNECTING TO SYSTEM {rs}[{g}##############{rs}] 76.8%]")
time.sleep(0.25)

osys("clear")
pr(f"{ly}CONNECTING TO SYSTEM {rs}[{g}###############{rs}] 88.4%]")
time.sleep(0.25)

osys("clear")
pr(f"{ly}CONNECTING TO SYSTEM {rs}[{g}################{rs}] 93.7%]")
time.sleep(0.25)

osys("clear")
pr(f"{ly}CONNECTING TO SYSTEM {rs}[{g}#################{rs}]({lg}√{rs}) 99.9%]")
time.sleep(0.25)

pr(f"{bc}CONNECTING DONE")
time.sleep(0.5)
pr("LOADING BINARIES..")
time.sleep(1)

osys("clear")
pr(banner)
pr(f"{gr}1) {w}AWS (Amazone-Web Services)")
pr(f"{gr}2) {w}GCE (Google Compute Engine)")
pr(f"{gr}3) {w}Azure (Microsoft Azure)")
pr(f"{gr}4) {w}OVH (OVH Cloud)")

choice = int(input(f"{by}Enter a Choice [1-4]:» ")) 

if choice == 1:
        print(f"Detecting IP of AWS..")
        time.sleep(1.45)
        pr(f"""
=======[ 
{c}Datacenter: {rs}"{aws()}"
{bc}IP Address:{rs} "{ip()}"
""")

if choice == 2:
        print(f"Detecting IP of GCE..")
        time.sleep(1.45)
        pr(f"""
{c}Datacenter: {rs}"{gce()}"
{bc}IP Address:{rs} "{ip()}"
""")

if choice == 3:
        print(f"Detecting IP of AZURE..")
        time.sleep(1.45)
        pr(f"""
{c}Datacenter: {rs}"{azure()}"
{bc}IP Address:{rs} "{ip()}"
""")

if choice == 4:
        print(f"Detecting IP of OVH..")
        time.sleep(1.45)
        pr(f"""
{c}Datacenter: {rs}"{ovh()}"
{bc}IP Address:{rs} "{ip()}"
""")

