from rich import print
from time import sleep

def printLyrics():
    lyrics = [
        ("Niggas ain't gotta respect", 0.05, 0.05),  #1
        ("Niggas just gotta accept", 0.05, 0.05),  #2
        ("I put that top left", 0.05, 0.05),  #3
        ("I love my crodie to death (Codeine)", 0.05, 0.05),  #4
        ("Hype Williams, Lil' X", 0.05, 0.05),  #5
        ("If you don't say it direct", 0.05, 0.05),  #6
        ("Could give a fuck, ayy, yeah, yeah", 2.1, 0.05),  #7
        ("I put some ice on her hand", 0.06, 0.05),  #8
        ("I let her take an advance", 0.05, 0.05),  #9
        ("Shit wasn't goin' as planned", 0.02, 0.05),  #10
        ("I put that shit in the van", 0.03, 0.05),  #11
        ("She gotta move with her friend", 0.03, 0.05),  #12
        ("Heard she went back to her man", 0.05, 0.05),  #13
        ("Give a fuck, ayy", 0.1, 0.05),  #14
        ("I just put a Wagen in the driveway, you know I did", 0.07, 0.05),  #15
        ("When I shoot my shot it's the Kawhi way, it's goin' in", 0.07, 0.05),  #16
        ("Me and lil' Sicko sittin' sideways, breakin' tens", 0.07, 0.05),  #17
        ("Used to be an antisocial nigga, now I'm makin' friends", 0.06, 0.05),  #18
        ("I just got a mansion out in Turks and it's a beachfront (okay)", 0.06, 0.05),  #19
        ("If she's bringin' four friends I know I'll hit at least one", 0.05, 0.05),  #20
        ("Got 'em all tannin' by the pool and they greased up", 0.05, 0.05),  #21
        ("Police in my city, man, I keep they pockets greased up (okay)", 0.08, 0.05),  #22
        ("Me and Capo tryna leave our mark and peace the East up", 0.09, 0.05),  #23
        ("Ain't nobody makin' too much money off the beef stuff (okay)", 0.07, 0.05),  #24
        ("But I beef a rapper 'cause I'm never with the sweet stuff", 0.08, 0.05),  #25
        ("Shawty came from Mexico she know she got the sweet stuff", 1.03, 0.05),  #26
        ("Ayy", 1.025, 0.05),  #27
        ("Niggas ain't gotta respect", 0.07, 0.05),  #28
        ("Niggas just gotta accept", 0.07, 0.05),  #29
        ("I put that top left", 0.04, 0.05),  #30
        ("I love my crodie to death (Codeine)", 0.05, 0.05),  #31
        ("Hype Williams, Lil' X", 0.05, 0.05),  #32
        ("If you don't say it direct", 0.05, 0.05),  #33
        ("Could give a fuck, ayy, yeah, yeah", 0.07, 0.05),  #34
        ("Racks all in my jeans and they Raf Simons (racks in my jeans, okay)", 0.05, 0.04),  #35
        ("Diamonds all in my teeth, I called up the dentist, yeah (okay)", 0.05, 0.04),  #36
        ("Got a Goyard bag, I threw them racks in it (my racks, yeah)", 0.4, 0.04),  #37
        ("Every time I'm home, you know I whip the Bentley (yeah, yeah, yeah", 0.05, 0.04),  #38
        ("I just threw these pills in my cup yeah, yeah (just threw these pills, uh", 0.05, 0.045),  #39
        ("Shawty just pulled up just to get fucked (shawty just pulled up", 0.05, 0.045),  #40
        ("But I only want top, yeah, for sure (only want top", 0.05, 0.04),  #41
        ("And I know I'm on top, but I want more (okay)", 0.7, 0.04),  #42
        ("Remember I used to sleep on the floor (with my, oh yeah)", 0.6, 0.045), #43
        ("Now every day I rock Christian Dior (okay, Yohji)", 0.05, 0.045), #44
        ("Now every day I gotta pour me a four (lean, lean, lean, lean)", 0.05, 0.049), #45
        ("Now every day I gotta pour me a four (lean, lean, lean, lean, okay)", 0.05, 0.049), #46
        ("I spent a hundred K last night in New York (yeah, yeah)" , 0.05, 0.049), #47
        ("I spent a hundred K the next day, I was bored (okay, okay, yeah)" , 0.05, 0.049), #48
        ("That Lam' truck got numbers on the board (okay, get it)" , 0.05, 0.049), #49
        ("Yeah, she keep textin' my phone, I'ma ignore (yeah, yeah, yeah, yeah)", 0.05, 0.049), #50
        ("Yeah (oh, yeah, yeah, yeah)", 0.05, 0.049), #51
        ("Ayy", 1.025, 0.05),  #52
        ("Niggas ain't gotta respect", 0.07, 0.05),  #53
        ("Niggas just gotta accept", 0.07, 0.05),  #54
        ("I put that top left", 0.04, 0.05),  #55
        ("I love my crodie to death (Codeine)", 0.05, 0.05),  #56
        ("Hype Williams, Lil' X", 0.05, 0.05),  #57
        ("If you don't say it direct", 0.05, 0.05),  #58
        ("Could give a fuck, ayy, yeah, yeah", 0.07, 0.05),  #59
        ]
    
    for line, line_delay, char_delay in lyrics:
        for char in line:
            print(char, end='', flush=True)
            sleep(char_delay)
        print()
        sleep(line_delay)

printLyrics()
