import random
import sqlite3
        
conn = sqlite3.connect('example.db')
cursor = conn.cursor()


while True:
    try:
        Input_ID = int(input("Put Discord ID: "))
        
        

        class account:
            def __init__(self, ID =  Input_ID):
                self.ID = int(ID)
                self.IP_Take = self.public_IP_Grabber()


            class public_IP_Grabber:
                def __init__(self):
                    self.ip_run = '.'.join(str(random.randint(20, 255)) for _ in range(4))

                def runIP(self):
                    try:
                        cursor.execute("""
                                        CREATE TABLE IF NOT EXISTS Ip_Taker (ID INTEGER PRIMARY KEY, IP INTEGER)
                                    """)

                

                        cursor.execute("SELECT * FROM Ip_Taker WHERE ID = ?", (account().ID,))
                        result = cursor.fetchall()

                        if result:
                            print(f"The IP of {result[0][0]}: {result[0][1]}")

                        else:
                            print('Now reput it, it has added the IP already')

                            
                            cursor.execute("INSERT INTO Ip_Taker (ID, IP) VALUES (?, ?)", (account().ID, self.ip_run))                              
                            conn.commit()
                        

                    except NameError:
                        print("An ID can not be a string")


                    
        ip1 = account().IP_Take
        ip1.runIP()
    
                

    except ValueError:
        print('There a string in the value,Re-Write the value.. :(')

    except NameError:
        print("Name not allowed")
    
