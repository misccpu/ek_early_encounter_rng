# EK Early RNG

A small Python utility for evaluating early-game encounters in Pokémon Emerald Kaizo.

The program simulates encounters across ten early-game locations, assigning each Pokémon a manually determined value. Each simulation generates one encounter per location, with duplicate Pokémon rerolled.

The total value of each set of encounters is calculated, and only sets with a score greater than 12 are displayed.

## The RNG Problem

Pokémon Emerald's RNG has a bug that can make early-game encounters particularly frustrating.

At power-on, the RNG seed is set to 0 and updates every frame. As a result, Pokémon generated on the same frame can be identical. This can severely limit encounter variety during the early game unless the ROM is patched to fix the problem.

This program provides a workaround by simulating encounters independently, allowing the user to explore different possible encounter combinations without relying on the game's RNG.

## Usage

Run `main.py` using Python.

Press **Enter** to generate a batch of 999 simulations. Press Enter again to generate another batch.

Type **q** and press Enter to quit.

## How It Works

- Encounter probabilities are defined manually for each location.
- Pokémon are assigned individual values based on their usefulness.
- Each simulation generates one encounter per location.
- Duplicate Pokémon are rerolled.
- The values of all encounters are added together.
- Only results with a total score greater than 12 are printed.

## Notes

This is a quick utility for exploring favorable early-game encounter combinations. Pokémon values are manually assigned and reflect the author's own evaluation of their usefulness.

The program does not attempt to model the entire game or determine an objectively optimal team.