# Early-Game Encounters: "True" RNG
# Donny Ebel
# Created | Modified : 3/30/24 | 12/15/26
#
# A quick little program to work around bad RNG in the early game of Emerald Kaizo.

import random

# Create data in lists
r101_percents = [20, 20, 10, 10, 10, 10, 5, 5, 4, 4, 1, 1]
r101_pokemon = ['wurmple', 'poochyena', 'caterpie', 'weedle', 'sentret', 'pidgey', 'zigzagoon', 'rattata', 'togepi',
                'igglybuff', 'cleffa', 'pichu']
r103_percents = [20, 20, 10, 10, 10, 10, 5, 5, 4, 4, 1, 1]
r103_pokemon = ['sunkern', 'wingull', 'ledyba', 'spearow', 'skitty', 'ekans', 'mareep', 'hoppip', 'poliwag', 'spoink',
                'aipom', 'taillow']
oldale_percents = [21, 20, 20, 20, 6, 5, 4, 4]
oldale_pokemon = ['vulpix', 'slugma', 'numel', 'growlithe', 'ponyta', 'magby', 'cyndaquil', 'charmander']
r102_percents = [20, 20, 10, 10, 10, 10, 5, 5, 4, 4, 1, 1]
r102_pokemon = ['meowth', 'sandshrew', 'nidoran-m', 'elektrike', 'hoothoot', 'gulpin', 'spinarak', 'spoink',
                'farfetch\'d', 'ralts', 'minun', 'pikachu']
petalburg_percents = [70, 30]
petalburg_pokemon = ['azurill', 'luvdisc']
r104_percents = [100]
r104_pokemon = ['magikarp']
woods_percents = [20, 20, 10, 10, 10, 10, 5, 5, 4, 4, 1, 1]
woods_pokemon = ['oddish', 'hoothoot', 'phanpy', 'teddiursa', 'bellsprout', 'pineco', 'illumise', 'volbeat', 'cascoon',
                 'silcoon', 'mankey', 'slakoth']
r116_percents = [20, 20, 10, 10, 10, 10, 5, 5, 4, 4, 1, 1]
r116_pokemon = ['grimer', 'makuhita', 'yanma', 'natu', 'paras', 'voltorb', 'spoink', 'chimecho', 'ralts', 'unown',
                'kakuna', 'metapod']
rustboro_percents = [20, 20, 10, 10, 10, 10, 5, 5, 4, 4, 1, 1]
rustboro_pokemon = ['shroomish', 'seedot', 'cacnea', 'bellsprout', 'oddish', 'hoppip', 'sunkern', 'roselia',
                    'chikorita', 'bulbasaur', 'exeggcute', 'lotad']
rusturf_percents = [20, 20, 14, 10, 10, 10, 5, 5, 4, 1, 1]
rusturf_pokemon = ['nosepass', 'geodude', 'onix', 'rhyhorn', 'phanpy', 'sandshrew', 'dunsparce', 'cubone', 'swinub',
                   'whismur', 'zubat']

locations = ['route 101', 'route 103', 'oldale\t', 'route 102', 'petalburg', 'route 104', 'the woods', 'route 116',
             'rustboro', 'rusturf']
percents = [r101_percents, r103_percents, oldale_percents, r102_percents, petalburg_percents, r104_percents,
            woods_percents, r116_percents, rustboro_percents, rusturf_percents]
pokemon = [r101_pokemon, r103_pokemon, oldale_pokemon, r102_pokemon, petalburg_pokemon, r104_pokemon, woods_pokemon,
           r116_pokemon, rustboro_pokemon, rusturf_pokemon]

pokemon_values = {'wurmple': 0, 'poochyena': -1, 'caterpie': 0, 'weedle': 0, 'sentret': -1, 'pidgey': 1,
                  'zigzagoon': 0, 'rattata': 0, 'togepi': 1, 'igglybuff': 0, 'cleffa': 1, 'pichu': 1, 'sunkern': 3,
                  'wingull': -1, 'ledyba': -1, 'spearow': 1, 'skitty': -1, 'ekans': -1, 'mareep': 0, 'hoppip': -1,
                  'poliwag': 0, 'spoink': 1, 'aipom': -1, 'taillow': 3, 'vulpix': -1, 'slugma': 2, 'numel': 2,
                  'growlithe': 0, 'ponyta': 0, 'magby': -1, 'cyndaquil': 0, 'charmander': 0, 'meowth': -1,
                  'sandshrew': 0, 'nidoran-m': 0, 'elektrike': 1, 'hoothoot': -1, 'gulpin': 0, 'spinarak': -1,
                  'farfetch\'d': -1, 'ralts': 3, 'minun': 1, 'pikachu': 1, 'azurill': 1, 'luvdisc': -1, 'magikarp': 0,
                  'oddish': 1, 'phanpy': 1, 'teddiursa': -1, 'bellsprout': 1, 'pineco': 1, 'illumise': 1, 'volbeat': -1,
                  'cascoon': -1, 'silcoon': -1, 'mankey': 3, 'slakoth': 3, 'grimer': 1, 'makuhita': 1, 'yanma': -1,
                  'natu': 1, 'paras': 1, 'voltorb': 1, 'chimecho': 3, 'unown': -1, 'kakuna': 0, 'metapod': 0,
                  'shroomish': 1, 'seedot': -1, 'cacnea': -1, 'roselia': -1, 'chikorita': 1, 'bulbasaur': 1,
                  'exeggcute': 3, 'lotad': 1, 'nosepass': -1, 'geodude': 3, 'onix': 1, 'rhyhorn': 1, 'dunsparce': -1,
                  'cubone': -1, 'swinub': -1, 'whismur': -1, 'zubat': -1}


# START

print("\nEK Early RNG")
print("This program simulates early-game encounters in Emerald Kaizo.")
print("Each batch runs 999 simulations and displays results with a score greater than 12.")
print("\nPress [Enter] to generate a batch.")
print("Type 'q' and press [Enter] to quit.")

batch = 1

while True:
    command = input("\nBatch " + str(batch) + " - Press [Enter] to begin, or 'q' to quit: ")

    if command.lower() == 'q':
        print("Exiting EK Early RNG.")
        break

    # for each simulation...
    for k in range(1, 1000):
        score = 0
        encounters = []

        # for each location...
        for i in range(0, len(locations)):
            found_encounter = False

            while not found_encounter:
                r = random.randint(1, 100)
                count = 0
                for j in range(0, len(percents[i])):
                    count = count + percents[i][j]
                    if r < count:
                        if pokemon[i][j] not in encounters:
                            encounters.append(pokemon[i][j])
                            score = score + pokemon_values[pokemon[i][j]]
                            found_encounter = True
                        break

        if score > 12:
            print("--", k, "--")
            for n in range(0, len(encounters)):
                print(locations[n], "\t", encounters[n])
            print("Score: \t", score, end="\n\n")

    print("Batch", batch, "complete.")
    batch = batch + 1
