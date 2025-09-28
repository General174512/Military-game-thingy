# Define the Characters
define a = Character("Anthony Albanese")
define x = Character("Xi Jinping")
define n = Character("Narrator")
define s = Character("Soldier")

# Declare images here
image control = "control center.avif"
image xi_jing_ping = "xi_jing_ping.png"
image anthony = "anthony.png"
image narrator = "Character 3 - Narrator.png"
image carrier = "Carrier Strike Group.jpeg"
image NATO = "Scene 2 - Strengthen Alliances.png"
image B2 = "b2 bomber.png"
image Soldier = "soldier.png"
image Parliment = "parliment house.png"
image beijing = "wassup beijing.png"
image missile = "Trident 2.png"
image reentry = "MIRV.png"
image nuclear ending = "Ending 2 - Nuclear Option.png"

# Declare positions
init:
    transform regular_spot:
        xalign 0
        yalign 1.0

# The game starts here.

label start:

    scene control

    show narrator at regular_spot

    n "Two great powers are on the brink of war. You are the head of state. Every choice will demand sacrifice — lives, resources, or ideals. Choose wisely..."
    n "War is inevitable. The enemy is watching closely. Every move now could tip the balance toward peace or total war."
menu:
    "Strengthen Alliances":
        jump call_for_support
    "Launch Limited Strikes":
        jump limited_strikes
    "Increase Intelligence Operations":
        jump intel

label call_for_support:

    scene NATO

    show anthony

    a "China’s recent actions have raised serious concerns for the stability and security of our region and the world. Australia has always stood for peace, diplomacy, and the rule of international law..."
    a "But we cannot ignore the reality that aggression and threats of conflict endanger not only our neighbours in the Indo-Pacific, but global security as a whole."
    a "Australia values our longstanding partnership with NATO, which is built on shared principles of democracy, freedom, and collective security. In this moment, unity is our greatest strength..."
    a "We call upon our NATO allies to stand with us in upholding international norms, deterring escalation, and supporting a free and open Indo-Pacific."
    a "Let us be clear: we seek no conflict..."
    jump peak

label limited_strikes:
    scene control
    show anthony
    a "Authorise precision strikes on their supply lines. We’ll weaken their war machine before it reaches our shores. These actions will be limited, targeted, and carefully executed — but we must accept the risk of retaliation. Sacrifice is inevitable, but hesitation would cost far more."

    scene B2
    pause
    show Soldier
    s "Prime Minister, this is Eagle Command. Strike package executed. Enemy convoys neutralised, depots burning. No civilian infrastructure hit. Mission a complete success, sir."

    scene control
    show anthony
    s "Good work… but this is only the beginning. They won’t take this lightly."
    jump peak

label intel:
    scene control
    show anthony
    a "Information is the sharpest weapon we possess. Deploy our agents, intercept their communications, and infiltrate their planning networks."
    a "If we succeed, we gain foresight..."
    a "...if we fail, we expose ourselves to war sooner than we’re prepared for."
    a "This is a dangerous gamble, but in war, knowledge can be the difference between."
    jump peak

label peak:
    scene control
    show narrator
    n "The conflict has reached its peak. All resources, strategies, and alliances have been tested. Now, one choice could determine humanity’s fate."
    jump choices

label choices:
    menu:
        "Full Scale Invasion":
            jump invasion_time
        "Defensive Posture":
            jump defense
        "Nuclear Option":
            jump confirm

label invasion_time:
    scene Parliment
    show anthony
    a "This is the final push. Our people have endured sacrifice, hardship, and loss — but today, we march forward to secure our future."
    a "We do not fight for conquest. We fight so that our children can live free, without fear of intimidation or tyranny. Stand with courage, for history will remember what we achieve this day."
    scene B2
    pause
    show Soldier
    s "Prime Minister, our divisions are breaching their outer defenses..."
    s "Many soldiers have been sacrificed, but morale is holding strong. If we press now, we can break through to their heartland."
    scene beijing
    show xi_jing_ping
    x "They dare to invade our soil?"
    x "Crush them. Let the world see the price of arrogance."
    x "If they seek to write history with blood, then we will flood the pages."
    jump end

label defense:
    scene Parliment
    show anthony
    a "Pull back the line. Every city, every family must be shielded from the storm. We will endure, and when the enemy overreaches, we will be ready."
    scene B2
    show Soldier
    s "Sir, fortifications are underway. Civilian shelters prepared. But every day we stay on the defensive, the enemy gains ground."
    scene beijing
    show xi_jing_ping
    x "Hiding behind walls? You delay the inevitable. We will press forward until there is nowhere left to hide."
    jump end

label confirm:
    scene control
    show narrator
    n "Are you sure?"
    menu:
        "Yes":
            jump nuke
        "No":
            jump choices

label nuke:
    scene Parliment
    show anthony
    a "If they will not yield, then we end this war in fire. God forgive us. Authorise the launch."
    jump nuke_2

label nuke_2:
    scene Parliment
    show Soldier
    s "Prime Minister…"
    s "...orders confirmed."
    s "Missiles away. May history forgive what we’ve done."
    scene missile
    pause
    scene reentry
    pause
    scene beijing
    show xi_jing_ping
    x "You have doomed us all."
    x "When the ashes settle, no one will remember who struck first! Only that humanity chose annihilation."
    scene nuclear ending
    pause
    jump end

    # This ends the game.

label end:
    return
