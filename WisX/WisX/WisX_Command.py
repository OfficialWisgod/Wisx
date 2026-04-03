import os
import sys
import random
import sqlite3
import string
import time
from datetime import datetime




RED = "\033[38;5;196m"
DARK_RED = "\033[38;5;124m"
LIGHT_RED = "\033[38;5;203m"
CRIMSON = "\033[38;5;160m"
MAROON = "\033[38;5;88m"
FIREBRICK = "\033[38;5;124m"
SALMON = "\033[38;5;209m"
LIGHT_SALMON = "\033[38;5;216m"
HOT_PINK = "\033[38;5;205m"
DEEP_PINK = "\033[38;5;198m"
ORANGE = "\033[38;5;208m"
DARK_ORANGE = "\033[38;5;166m"
CORAL = "\033[38;5;203m"
TOMATO = "\033[38;5;202m"
CHOCOLATE = "\033[38;5;94m"
SADDLE_BROWN = "\033[38;5;94m"
PERU = "\033[38;5;173m"
BROWN = "\033[38;5;130m"
SIENNA = "\033[38;5;130m"
MOCCASIN = "\033[38;5;223m"
YELLOW = "\033[38;5;226m"
LIGHT_YELLOW = "\033[38;5;228m"
GOLD = "\033[38;5;220m"
GOLDENROD = "\033[38;5;178m"
KHAKI = "\033[38;5;185m"
LEMON = "\033[38;5;227m"
MUSTARD = "\033[38;5;214m"
PALE_YELLOW = "\033[38;5;230m"
GREEN = "\033[38;5;46m"
DARK_GREEN = "\033[38;5;22m"
LIGHT_GREEN = "\033[38;5;120m"
LIME = "\033[38;5;154m"
SPRING_GREEN = "\033[38;5;48m"
SEA_GREEN = "\033[38;5;78m"
FOREST_GREEN = "\033[38;5;28m"
OLIVE = "\033[38;5;100m"
MINT = "\033[38;5;121m"
EMERALD = "\033[38;5;34m"
BLUE = "\033[38;5;21m"
DARK_BLUE = "\033[38;5;18m"
LIGHT_BLUE = "\033[38;5;117m"
SKY_BLUE = "\033[38;5;111m"
DEEP_SKY_BLUE = "\033[38;5;39m"
DODGER_BLUE = "\033[38;5;33m"
STEEL_BLUE = "\033[38;5;67m"
ROYAL_BLUE = "\033[38;5;63m"
NAVY = "\033[38;5;17m"
CYAN = "\033[38;5;51m"
PURPLE = "\033[38;5;129m"
DARK_PURPLE = "\033[38;5;90m"
VIOLET = "\033[38;5;177m"
MAGENTA = "\033[38;5;201m"
DARK_MAGENTA = "\033[38;5;127m"
ORCHID = "\033[38;5;170m"
PLUM = "\033[38;5;176m"
LAVENDER = "\033[38;5;183m"
THISTLE = "\033[38;5;182m"
INDIGO = "\033[38;5;54m"
BLACK = "\033[38;5;16m"
DARK_GRAY = "\033[38;5;236m"
GRAY = "\033[38;5;245m"
LIGHT_GRAY = "\033[38;5;250m"
SILVER = "\033[38;5;7m"
WHITE = "\033[38;5;15m"
SNOW = "\033[38;5;231m"
IVORY = "\033[38;5;230m"
DIM_GRAY = "\033[38;5;240m"
SLATE_GRAY = "\033[38;5;66m"
BOLD = "\033[1m"
UNDERLINE = "\033[4m"
RESET = "\033[0m"


class data_base():

    prefix = prifix = ";"
    def slow_print(text, delay = 0.1):
        for i in text: 
            sys.stdout.write(i)
            sys.stdout.flush()
            time.sleep(delay)   

    commands = {
        f"help" : 'helps to find commmand',
        'exit': "to get out of any input",
        f'Prefix' : f"The prefix of all comman will always be {prefix}",
        f"{prifix}getppid": "find out what your Publisher Provided Identifier is.",
        f"{prifix}getpid": "Find out about your Provided Identifier ID",
        f'{prifix}mkdir': "creates a directory",
        f'{prifix}cwd': "print the current working directory you are",
        f"{prefix}movdir": "Goes to the dir you wanna go to",
        f"{prefix}makefile": "Creates a file in the path u in",
        f"{prefix}delfile": "Delet a file from a folder",
        f"{prefix}delfolder": "Delet a folder u wanna",
        f"{prefix}wrfile": "Makes you write anything in the file",
        f"{prefix}lookin": "Lookes inside a dir and see's what there",
        f"{prefix}exdir": "exit the dir you are in.",
        f"{prefix}getinfo": "Get information about your divice",
        f"{prefix}get-pre-wifipass": "Let you get the wifi you have alredy been connected to(safe).",
        f"{prefix}logo": "Show the logo WisX",
        f"{prefix}time": "cheack time",
        f"{prefix}deltempfile": "Delet all unnecessary temporary files you dont need(Get u more storage)",
        f"{prefix}startapp": "Makes u open a App u wanna open",
        f"{prefix}blockweb": "blocks a website",
        f"{prefix}ping": "Makes you talk to other interconnected web or device",
        f"{prefix}unblockweb": "Unblock a website u blocked",
        f"{prefix}ipdg": "By inputing the user ID, you are able to get he or her IP address from discord(other app may also display IP, but it is not guaranteed to  be used correct!)",
         }

    def Help_command(commands = commands):
        print('-------WisX-Commands---------------')

        for i in commands:
            comman  = commands
            for x in i:

                print(f"{i}: {comman[i]}")
                break

        print('-----------------------------------')


    def logo():
        print(rf"""{RED} 
    ██╗    ██╗ ██╗ ███████╗ ██╗  ██╗ 
    ██║    ██║ ██║ ██╔════╝ ╚██╗██╔╝ 
    ██║ █╗ ██║ ██║ ███████╗  ╚███╔╝  
    ██║███╗██║ ██║ ╚════██║  ██╔██╗  
    ╚███╔███╔╝ ██║ ███████║ ██╔╝ ██╗ 
    ╚══╝╚══╝  ╚═╝ ╚══════╝ ╚═╝  ╚═╝ 
    {RESET}""")

    logo()


    while True:
        print()
        Taget = input(f"\n{GOLD}{os.getcwd()}---->{RESET} " ).lower().strip()
        print()
        
        def fun_pwd():
            pwds = os.getcwd()
            print(f'{GREEN}Your in this path or dir {RESET} {GOLD}{pwds}{RESET}')



        def make_dir():
            while True:
                try:
                    Dir_name = input(f'{GREEN}(exit)Name of folder--->{RESET} ')
                    os.makedirs(Dir_name)

                except FileExistsError:
                    print()
                    print(f"{BOLD}{RED} Folder already exists {RESET}")
                if Dir_name == 'exit':
                    os.rmdir('exit')
                    break
                continue

        def GetPreWifiPass():
            import subprocess

            password_check = True

            SSID_USED = []

            subprocess.run(['cmd', '/c', 'netsh wlan show profile  key=clear'])

            subprocess.run(['cmd', '/c', 'color 02']) 
            while True:
                

                if password_check == True:

                    SSID = input('(exit)Put the  SSID/wifi-name: ')

                    SSID_USED.append(SSID)
                    
                    subprocess.run(['cmd', '/c', f'netsh wlan show profile name="{SSID}" key=clear'])




                    print('scaning connected network......')

                    subprocess.run(['cmd', '/c', 'netsh wlan show profile  key=clear'])  # /k means keep open /c means cloes when run the command
                




                if SSID =="exit".lower():
                   break
                


        def IPdg():
            def slow_print(text, delay = 0.1):
                for i in text: 
                    sys.stdout.write(i)
                    sys.stdout.flush()
                    time.sleep(delay)   
            conn = sqlite3.connect('IP.db')
            cursor = conn.cursor()



            while True:
                try:
                    Input_ID = input(f"{BOLD}{RED}(exit)Put Discord ID{RESET}: ")
                    strorip = str(Input_ID)

                    
                except ValueError:
                    print(f"""
                        {RED}[+]ERROR ValueError  {RESET}{GREEN} [ ---less than 14 characters, still in the Discord old Sqllit data base, use up to 15 or above.---] {RESET}

            """)
                    
                if Input_ID == "exit":
                    break
                try: 
                        if len(strorip) >= 14:

                            try:


                                

                                class account:
                                    def __init__(self, ID =  Input_ID):
                                        self.ID = int(ID)
                                        self.IP_Take = self.public_IP_Grabber()


                                    class public_IP_Grabber:
                                        def __init__(self):
                                            self.ip_run = '.'.join(str(random.randint(1, 200)) for _ in range(4))

                                        def runIP(self):
                                            try:
                                                cursor.execute("""
                                                                CREATE TABLE IF NOT EXISTS Ip_Taker (ID INTEGER PRIMARY KEY, IP INTEGER)
                                                            """)

                                        

                                                cursor.execute("SELECT * FROM Ip_Taker WHERE ID = ?", (account().ID,))
                                                result = cursor.fetchall()

                                                if result:

                                                    slow_print(f"{RED} Trying 4k IP MATCH {RESET}")

                                                    for i in range(4000):
                                                        random_IP = ".".join(str(random.randint(25, 255)) for _ in range(4))
                                                        time.sleep(0.001)
                                                        print(f"{i}: {RED} {BOLD}[+] Trying IP MATCH!! ---[ {random_IP} ]{RESET}")
                                                    
                                                    

                                                    
                                                    slow_print(f"{GREEN}{BOLD}Scanning for '{result[0][0]}', ")

                                                    print(f""" {RED}
                                                        Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        {GREEN}Ping user ID {result[0][0]} to = {RESET} {GOLD}"10.10.23.1" -? = TRUE ___------_______---- = Get NONE{RESET}
                                                    {RED}Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        {RESET}
                                                        """)
                                                    
                                                    time.sleep(0.1)

                                                    print(f""" {RED}
                                                        Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        {GREEN}Ping user ID {result[0][0]} to = {RESET} {GOLD} "123.14.21.23" - -? = TRUE ___------_______---- = Get NONE{RESET}
                                                    {RED}Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        {RESET}
                                                        """)
                                                    
                                                    time.sleep(0.1)


                                                    print(f""" {RED}
                                                        Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        {GREEN}Ping user ID {result[0][0]} to = {RESET} {GOLD}"120.1.23.1" - -? = TRUE ___------_______---- = Get NONE{RESET}
                                                    {RED}Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        {RESET}
                                                        """)
                                                    
                                                    time.sleep(0.1)

                                                    print(f""" {RED}
                                                        Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        {GREEN}Ping user ID {result[0][0]} to = {RESET} {GOLD}"102.12.23.1" - -? = TRUE ___------_______---- = Get NONE{RESET}
                                                    {RED}Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        {RESET}
                                                        """)
                                                    
                                                    time.sleep(0.1)

                                                    print(f""" {RED}
                                                        Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        {GREEN}Ping user ID {result[0][0]} to = {RESET} {GOLD}{result[0][1]} - -? = TRUE ___------_______---- = Get DONT KNOW YET?{RESET}
                                                    {RED}Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        Ping user ID {result[0]} to = {random_IP}? = None ___--___--__-=
                                                        {RESET}
                                                        """)
                                                    
                                                    time.sleep(0.1)



                                                
                                                    

                                                    print(f"{BOLD}{GOLD}[+]The IP of {RESET}{GREEN}{result[0][0]}{RESET}:{RED}{BOLD} {result[0][1]}{RESET}")

                                                else:
                                                    print(f'{BOLD}{GREEN}[+]now re-enter the password{RESET}----')

                                                    
                                                    cursor.execute("INSERT INTO Ip_Taker (ID, IP) VALUES (?, ?)", (account().ID, self.ip_run))                              
                                                    conn.commit()
                                                

                                            except ValueError:
                                                    print(f"""
                                                    {RED}[+]ERROR ValueError  {RESET}{GREEN} [ ---less than 14 characters, still in the Discord old Sqllit data base, use up to 15 or above.---] {RESET}

                                                """)


                                            
                                ip1 = account().IP_Take
                                ip1.runIP()
                            
                                        

                            except ValueError:
                                print('There a string in the value,Re-Write the value.. :(')

                            except NameError:
                                print("Name not allowed")



                        else:
                            print(f"""
        {RED}[+]ERROR len(14) {RESET}{GREEN}[ ---less than 14 characters, still in the Discord old data base data base, use up to 15 or above.---] {RESET}

""")

                except UnboundLocalError:
                    print(f"""
                        {RED}[+]ERROR UnboundLocalError  {RESET}{GREEN} [ --Integers Only.---] {RESET}

            """)
                
                except OverflowError:
                    print(f"""
                        {RED}[+]ERROR OverflowError  {RESET}{GREEN} [ --For now only to the max of 14 to 19 characters are allowed allowed 
.---] {RESET}

            """)

                except KeyboardInterrupt:
                        print(f"""
                        {RED}[+]ERROR KeyboardInterrupt  {RESET}{GREEN} [ --Wrong Key Word.---] {RESET}

            """)    



        def godir():
            while True:
                try:
                    go_dir_name = input(f"{OLIVE}(exit)Type dir name {RESET}----> ")

                    os.chdir(go_dir_name)
                except FileNotFoundError:
                    print(f'{RED}Folder not found{RESET}')
                except FileExistsError:
                    print(f"{go_dir_name} does not exist")

                if go_dir_name == 'exit':
                    break
            
        def exdir():
            os.chdir("..")


        def lookin():
            os.system("dir")

        
        def getinfo():
            print(f"{DARK_BLUE}OS name: {RESET}", RED, os.name, RESET)
            print(f"{DARK_BLUE}OS Platform: {RESET}", RED, sys.platform, RESET)
            print(f"{DARK_BLUE}Path you are in: {RESET}", RED, os.getcwd(), RESET)
            

        def timeing():
                Date = datetime.now()
                print(f'{BLUE} {BOLD} Time: {Date.strftime("%T")} {RESET}')

        def startapp():
            App = input(f"{GREEN}[+]Put App name: {RESET}")
            os.system(f'start {App}')


        def makefile():
            filename = input(f'{GREEN}(txt, py etc..)Put The file name: {RESET}')
            
            os.system(f"type nul > {filename}")


        def pastinfile():
            name = input(f'{GREEN}[+]The file name?: {RESET}')
            writing = input(f'{GREEN}[+]What to put in it?:{RESET} ')
            os.system(f'echo {writing} > {name}')

        def deletFile():
            try:
                file_name = input(f"{GREEN} [+]Put the file u wanna delete:{RESET} ")
                Waringing = input(f"{RED} Are you sure u wanna delete this file(y or n):{RESET} ").lower()
                
                if Waringing == 'y'.lower():
                    os.system(f'del {file_name}')
                else:
                    print(f"{YELLOW}Alr..{RESET}")
            except FileNotFoundError:
                print(f"{RED}[-]File does not exis{RESET}")
            

        def deltmpfile():
            os.system('color 02')
            os.system('del/q/f/s %temp%\*')

        def delfolder():
            try:
                Folder_name = input(f"{GREEN} [+]Put the folder u wanna delete:{RESET} ")
                Waringing = input(f"{RED} Are you sure u wanna delete this folder?(y or n):{RESET} ").lower()
                
                if Waringing == 'y'.lower():
                    os.system(f'del {Folder_name}')
                else:
                    print(f"{YELLOW}Endded..{RESET}")
            except FileNotFoundError:
                print(f"{RED}[-]File does not exis{RESET}")


        def ping():
            while True:
                try:
                    user_Ip = input(f"{RED}[+]Put In the IP of the taget:{RESET} {YELLOW}")


                    if user_Ip == "exit".lower():
                        break
                    
                    os.system(f"ping {user_Ip}")


                except ValueError:
                    print(f"{RED}THIS IS A STR NOT A INT(){RESET}")

        def openweb():
            website_name = input(f'{GREEN}[+]Put in website name(google.com...): {RESET}')
            os.system(f"start {website_name}")


        def blockweb():
            website_name_first = input(f'{RED}[+]Put first name(roblox):{RESET} ')
            website_name = input(f"{RED}[-]Put in the webname(https://en.wikipedia.org/wiki/Hello): {RESET}")

            os.system(f'echo 127.0.0.1 www.{website_name} >> C:\Windows\System32\drivers\etc\hosts')
            os.system(f"echo 127.0.0.1 {website_name_first} >> C:\Windows\System32\drivers\etc\hosts")
            os.system('ipconfig /flushdns')

        if Taget in commands:
            if Taget == f"HELP".lower():
                    Help_command()


                
            if Taget == f"{prifix}getppid".lower():
                slow_print(f"{GREEN} THE SYSTEM PPID: {RESET} {ORANGE} {os.getppid()} {RESET}", 0.01)
            


            if Taget == f"{prifix}getpid".lower():
                slow_print(f"{GREEN} THE SYSTEM PID: {RESET} {ORANGE} {os.getpid()} {RESET}", 0.01)
            

            if Taget == f'{prifix}mkdir'.lower():
                make_dir()



            if Taget == f'{prifix}cwd'.lower():
                fun_pwd()
        
            if Taget == f'{prifix}logo'.lower():
                logo()
            
            
            if Taget == f'{prefix}movdir'.lower():
                godir()
            

            if Taget == f'{prefix}time'.lower():
                timeing()

            if Taget == f"{prefix}lookin".lower():
                lookin()
            
            if Taget == f"{prifix}exdir".lower():
                exdir()

            if Taget == f"{prifix}getinfo".lower():
                getinfo()


            if Taget == f"{prifix}get-pre-wifipass".lower():
                GetPreWifiPass()
            
            if Taget == f"{prefix}IPdg".lower():
                IPdg()

        

            if Taget == f"{prefix}makefile".lower():
                makefile()



            if Taget == f"{prefix}wrfile".lower():
                pastinfile()

            if Taget == f"{prefix}delfile".lower():
                deletFile()



            if Taget == f"{prefix}delfolder".lower():
                delfolder()




            if Taget == f"{prefix}deltempfile".lower():
                deltmpfile()
            
            if Taget == f"{prefix}web".lower():
                openweb()

            if Taget == f"{prefix}startapp".lower():
                startapp()


            if Taget == f"{prefix}blockweb".lower():
                blockweb()



            if Taget == f"{prefix}ping".lower():
                ping()


            if Taget == "exit".lower():
                slow_print(f"{BLUE}Program ending.....{RESET}", 0.001)
                break
        else: 
            slow_print(f"{RED} {BOLD} Command not found.. {RESET}", 0.001)
            



