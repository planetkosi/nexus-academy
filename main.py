import random
import time
import json
 
# [Attack Damage Minimum, Attack Damage Maximum, Chance To Hit]
Attacks = {
    "slash": [30,50,1],
    "stab": [25,45,0.7],
    "scratch": [20,40,0.8],
    "thrust": [35, 55, 0.6],
    "cleave": [40, 60, 0.5],
    "crosscut": [45, 65, 0.4],
    "whirlwind slash": [50, 70, 0.3],
    "arrow shower": [50, 70, 0.3],
    "blade dance": [55, 75, 0.3],
    "dual strike": [60, 80, 0.2],
    "sword burst": [65, 85, 0.2],
    "fireball":[50,75,0.5],
    "penetration":[9999999,99999999,0.01],
    "thunderbolt": [60, 80, 0.4],
    "ice shard": [40, 60, 0.6],
    "poison sting": [20, 35, 0.8],
    "earthquake": [70, 90, 0.3],
    "whirlwind": [55, 70, 0.6],
    "acid splash": [35, 55, 0.7],
    "lava burst": [65, 85, 0.5],
    "hunter’s focus": [30,50,1],
    "quick shot": [30,50,1],
    "backstep": [30,50,1], 
    "windrazor": [30,50,1], 
    "arrow barrage": [30,50,1], 
    "dragon piercer": [30,50,1],
    "scratch": [20,40,0.8], 
    "op": [10000, 50000, 0.99],
    "revop": [0, 0, 0],
    "day of judgement": [100000, 50000000, 1.0]
    }
 
Classes = [
    {"Name":"Knight","HP":250,"Attacks":["sword burst","slash","crosscut"]},
    {"Name":"Mage","HP":75,"Attacks":["thunderbolt","fireball","whirlwind","earthquake"]},
    {"Name":"Rogue","HP":100,"Attacks":["slash","stab","blade dance"]},
    {"Name":"Archer","HP":150,"Attacks":["arrow shower","slash","stab"]}
    ]

Enemies = {
    "Goblin":{"HP":100,"XPMin":10,"XPMax":20,"Attacks":["slash","stab"]},
    "God":{"HP":1,"XPMin":1000,"XPMax":100000,"Attacks":["op","Day of Judgement"]},
    "Student":{"HP":100,"XPMin":10,"XPMax":20,"Attacks":["slash","stab"]},
    "Wolf":{"HP":150,"XPMin":15,"XPMax":30,"Attacks":["slash","stab","Scratch"]}
    }
 
Character = None
name = None
class PlayerCharacter:
    Gold = 10
    HP = 0
    XP = 0
    Rank = 1
    Class = {}
    Name = ""
 
    def __init__(self, role = None):
        if role == None:
            self.Class = random.choice(Classes)
        else:
            self.Class = role
        self.HP = self.Class["HP"]

    def giveXP(self, xp):
        self.XP += xp

        rankXP = 100 * self.Rank
        while self.XP >= rankXP:
            print("Character has ranked up!")
            self.Rank += 1
            rankXP = 100 * self.Rank

class Battle:
    EnemyData = {}
    EnemyName = ""
    HP = 0
    Won = False
    PlayerMoveFirst = True

    def __init__(self, enemy, playermovefirst = True):
        self.EnemyData = Enemies[enemy]
        self.EnemyName = enemy
        self.PlayerMoveFirst = playermovefirst

    def _doplayermove(self):
        global Character
        print("Your HP: {}".format(Character.HP))
        print("Enemy HP: {}".format(self.HP))
        print("Moves: {}".format(", ".join(Character.Class["Attacks"]).title()))

        attack = None
        while not attack:
            attack = input("Enter an attack: ").lower()
            if not attack in Character.Class["Attacks"]:
                print("Enter a valid move")
                attack = None

        attackdata = Attacks[attack]

        print("You did {}".format(attack))

        hitchance = random.randint(1,100)/100
        hits = hitchance <= attackdata[2]

        if hits:
            dmg = random.randint(attackdata[0], attackdata[1])
            self.HP -= dmg
            self.HP = max(self.HP, 0)
            print("It did {} damage, the enemy is at {}HP.".format(dmg, self.HP))
        else:
            print("Miss!")

        time.sleep(1)
        print("")
        

    def _doenemymove(self):
        global Character
        attack = random.choice(self.EnemyData["Attacks"])
        attackdata = Attacks[attack]

        print("{} did {}".format(self.EnemyName, attack))
        
        hitchance = random.randint(1,100)/100
        hits = hitchance <= attackdata[2]

        if hits:
            dmg = random.randint(attackdata[0], attackdata[1])
            Character.HP -= dmg
            Character.HP = max(Character.HP, 0)
            print("It did {} damage, you're now at {}HP.".format(dmg, Character.HP))
        else:
            print("Miss!")

        time.sleep(1)
        print("")

    def _domoves(self):
        global Character
        while self.HP > 0 and Character.HP > 0:
            print("\n"*49)
            if self.PlayerMoveFirst:
                self._doplayermove()
                if self.HP <= 0:
                    break
                self._doenemymove()
            else:
                self._doenemymove()
                if Character.HP <= 0:
                    break
                self._doplayermove()

        if Character.HP > 0:
            xp = random.randint(self.EnemyData["XPMin"], self.EnemyData["XPMax"])
            Character.giveXP(xp)
            print("You win!")
            self.Won = True
            time.sleep(3)

    def start(self):
        self.HP = self.EnemyData["HP"]
        self._domoves()
        return self

#def testing():
#    global Character, name
#    Character = PlayerCharacter()

#    battle = Battle("God", False)
#    print("Did win:", battle.start().Won)
        
def beginning():
    global Character, name
    print("\n"*49)
    name = input("Enter your name hero: ")
    print("\n"*49)
    print("""
Your journey begins in a dimly lit chamber, its walls adorned with
ancient runes and relics of a forgotten age.
The air is thick with anticipation as you step forward into the
unknown.
 
As you traverse through winding corridors and treacherous paths, you
come upon a majestic hall bathed in moonlight.
Here, in the heart of the kingdom, you encounter the fabled Hall of Heroes.""")
    input()
    print("""
Before you lie four grand statues, each representing a legendary hero
of old. Their spirits linger, awaiting the arrival of a new champion to
carry on their legacy.""")
    input()
    
    character_class = input("""
Choose Your Path:

Approach the Knight: Embrace the path of valor and become the stalwart
protector of the realm.

Seek the Mage: Delve into the arcane mysteries and wield the powers of
magic to shape the world.
    
Embrace the Rogue: Dance with shadows and master the art of stealth to
outwit your foes.
    
Honor the Archer: Become one with the wilds and unleash the precision
of your bow upon the enemies of nature.
    
Choose wisely, for your destiny awaits:""")
    
    # Flag to check if the class is found
    class_found = False
    
    for char_class in Classes:
        if character_class.lower() == char_class["Name"].lower():
            print(f"You have chosen the path of the {char_class['Name']}. Prepare to embark on your journey!")
            print(f"HP: {char_class['HP']}")
            Character = PlayerCharacter(char_class)
            Character.name = ""
            class_found = True
            break
    
    if not class_found:
        print("Invalid choice. Please select one of the available paths.")
    else:
        print("The door creaks open, and guards enter the room.")
        time.sleep(0.5)
        print("The guards congratulate you on your chosen path and pledge their support.")
        time.sleep(0.5)
        print("They lead you through a secret passage behind the Hall of Heroes.")
        time.sleep(0.5)
        print("Ascending a hidden staircase, you emerge into a grand academy,")
        time.sleep(0.5)
        print("where your training as a hero will begin.")
        mainstory()
    
def mainstory():
    print("you find yourself being put in a group consisting of 9 other people")
    input()
    print("""
??? - Welcome to Nexus Academy initiates, my name
is Ravena, Lyra Ravena, enjoy your time at this
academy and make us proud... and remember all students
who have graduated from
this academy have been the best of the best no matte
what field they have gone into.""")
    input()
    fight_No1()
def fight_No1():
    print("For now you shall all partner up and fight")
    input()
    print("James - I hope to have a good match... friend")
    if not Battle("Student").start().Won:
        return
    
def startGame():
    beginning()
    #fight_No1()

#testing()
while True:
    startGame()
    time.sleep(5)

