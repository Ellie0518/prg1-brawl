import random
import time

spelare_hp = 150
fiende_hp = 150

spelare_skada = random.randint(10, 20)
fiende_skada = random.randint(10, 25)

name = input("Vad heter laget?")
print(f"Hej {name} välkommen till spelet Volleyboll Masters.")
print ("Det lag som först har 0 hp förlorar!")

print("Tappar hp om andra laget vinner bollen.")

print(f"Matchstart! {name} börjar med serven")
val = input("Vad vill du serva?(överarms/underarms)")

for i in range(3, 0, -1):
    print(i)
    time.sleep(0.3)
print ("Serven går över...")

if val == "överarms":
    fiende_hp -= random.randint (10, 25)
    print(f"{name} lag vann med serves! Nu har fiende laget {fiende_hp} hp kvar.")

elif val == "underarms":
    spelare_hp -= random.randint (10, 20)
    print(f"fiende lag gör en spike ner i marken och vinner. Nu har {name} laget {spelare_hp} hp kvar.")

else:
     print("Ogiltigt val")
     exit()

while True:
    print("\n1. Fortsätt spela")
    print("2. Avsluta spelet")
    val = input("välj: ")

    if val == "1":
            print("Vi fortsätter spelet.")
        
            while spelare_hp > 0 and fiende_hp > 0:
                spelare_skada = random.randint(10, 25)
                fiende_skada = random.randint(10, 20)
                fiende_hp -= spelare_skada
                spelare_hp -= fiende_skada
                print(f"{name} laget gör {spelare_skada} skada på fiende laget. Fiende laget har nu {fiende_hp} hp kvar.")
                print(f"Fiende laget gör {fiende_skada} skada på {name} laget. {name} laget har nu {spelare_hp} hp kvar.")

            if spelare_hp <= 0:

                print("LOSE")
                print(f"{name} laget förlorade första matchen.")
            
            else:
                fiende_hp <= 0

                print(f"{name} VINNER FÖRSTA MATCHEN!")
            print("Vill du spela igen? (ja/nej)")
            svar = input("Skriv ja eller nej: ")


            if svar == "nej":
                print("Spelet avslutas, ses en annan gång.")
                exit()
            elif svar == "ja":
                print("spelet startar om, lycka till!")
            while True:
                    print("\n1. Fortsätt spela")
                    print("2. Visa status")
                    print("3. Avsluta spelet")
                    val = input("välj: ")

                    if val == "1":
                        print("Vi fortsätter spelet.")
                        spelare_hp = 150
                        fiende_hp = 150
                        while spelare_hp > 0 and fiende_hp > 0:
                            spelare_skada = random.randint(10, 25)
                            fiende_skada = random.randint(10, 20)
                            spelare_hp -= fiende_skada
                            fiende_hp -= spelare_skada
                            print(f"{name} laget gör {spelare_skada} skada på fiende")
                            print(f"Fiende laget gör {fiende_skada} skada på {name} laget")

                        if spelare_hp <= 0:
                             
                             print("Du förlorade mathcen..")
                        else:
                             print(f"{name} VANN MATCHEN!")
                        print("Vill du spela igen? (ja/nej)")
                        svar = input("Skriv ja eller nej: ")
                        if svar == "ja":
                             print("Spelet startar om, lycka till!")
                             while True:
                                    print("\n1. Fortsätt spela")
                                    print("2. Visa status")
                                    print("3. Avsluta spelet")
                                    val = input("välj: ")
    
                                    if val == "1":
                                        print("Vi fortsätter spelet.")
                                        spelare_hp = 150
                                        fiende_hp = 150
                                        while spelare_hp > 0 and fiende_hp > 0:
                                            spelare_skada = random.randint(10, 25)
                                            fiende_skada = random.randint(10, 20)
                                            spelare_hp -= fiende_skada
                                            fiende_hp -= spelare_skada
                                            print(f"{name} laget gör {spelare_skada} skada på fiende")
                                            print(f"Fiende laget gör {fiende_skada} skada på {name} laget")
    
                                        if spelare_hp <= 0:
                                            print("Du förlorade mathcen..")
                                        else:
                                            print(f"{name} VANN MATCHEN!")
                                            print("Det var den sista matchen, kom tillbaka en annan gång.")
                                            exit()
                                    elif val == "2":
                                         print(f"Statusen för laget {name} är {spelare_hp}, statusen för fiende är {fiende_hp}")
                                    elif val == "3":
                                         print("Spelet avslutas, kom tillbaka en annan gång.")
                                         exit()
                                    else:
                                         print("Ogiltigt svar, vänligen välj 1, 2 eller 3")
                        else:
                             print("Spelet avslutas, kom tillbaka en annan gång.")
                        exit()
                    elif val == "2":
                         print(f"Statusen för laget {name} är {spelare_hp}, status för fiende är {fiende_hp}")
                    elif val == "3":
                         print("Spelet avslutas, kom tillbaka en annan gång.")
                         exit()
                    else:
                         print("Ogiltigt svar, vänligen välj 1, 2 eller 3")

            else:
                 svar == "nej"
                 print("Spelet avslutas, tack för att du spelade.")
                 exit()

    elif val == "2": 
            print("Okej ses nästa gång.")
    else:
            print("Ogiltigt val")
            exit()

    exit() 
