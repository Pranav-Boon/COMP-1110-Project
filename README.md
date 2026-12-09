# Physics Calculator

#### Interactive app: [https://comp1110-physics-calculator.ai.studio/]
#### Team: Pranav Booneeady(T00799598), Santatra Raharifidinirina(T00779639), Mwelwa Chikoya(T00767901) — COMP 1110, Fall 2026
#### Repository: [https://github.com/Pranav-Boon/COMP-1110-Project.git]

## Description
Physics Calculator is a menu-driven terminal program for students studying introductory physics. It covers kinematics, gravitation and thermal physics. The user picks a subject, a formula and the variable they want to search for, then types the known values.

### A note on project layout
The assignment asks for `project.py` (with `main()` and at least nine functions) and a single `test_project.py` at the top level. 
**We did not follow this layout.** Our `project.py` contains only `main()`, while the other functions and the tests are split by subject inside `Physics/`.

## The files
- `project.py`: `main()` shows the subject menu and calls the chosen module until the user quits.
- `Physics/kinematics.py`: displacement, velocity and timeless equations, their menus, and the `askNumber()` input function.
- `Physics/gravitation.py`: calculations and menus for force, acceleration, potential energy and orbital velocity.
- `Physics/thermodynamics.py`: specific heat capacity, gas pressure, ideal gas law and heat energy.
- `Physics/test_kinematics.py`: checks the rearranged formulas, division by zero, square roots of negatives and the error message.
- `Physics/test_gravitation.py`: checks each calculation, the negative sign of potential energy and the value of G.
- `Physics/test_thermodynamics.py`: checks example arithmetic.

The program uses only the standard library. Testing requires `pytest`. There is no data folder.

## Design decisions
We split the code by subject so each area has its own file and menu. This keeps `project.py` short and lets each part be read separately.

In kinematics and gravitation, calculations are separate from `input()` and `print()`, so tests can call a formula directly with known values.

- Kinematics helpers return `None` when a calculation fails, and the menu explains why. Negative values are allowed because velocity and acceleration have direction. 
- Gravitation instead requires every typed value to be positive. For potential energy, the user enters the size of E without the minus sign.
- The kinematics menus store their options in lists, keeping them together and easy to edit.
- Gravitation tests allow a 0.1% difference because floating-point results and rounded reference values are not exact.
- Thermodynamics reuses `askNumber()` from kinematics instead of repeating input validation.

## How to run it
Python 3.10 or newer is required because kinematics uses `match`. From the top-level folder:

```bash
python3 project.py
```

## How to run the tests
```bash
pip install pytest
pytest Physics
```

## Known limitations
- Thermodynamics does not handle division by zero, so the program can crash.
- Thermodynamics accepts physically impossible values, such as negative mass.
- Some thermal prompts repeat "Enter", and finding heat energy under Specific Heat Capacity asks for mass twice.
- Thermodynamics functions print results instead of returning them, which makes them harder to test.

## Individual contributions
- Pranav Booneeady: 
    * Everything in `gravitation.py` and `test_gravitation.py`
- Santatra Raharifidinirina: 
    * Everything in `kinematics.py` and `test_kinematics.py`
- Mwelwa Chikoya :
    * Everything in `thermodynamics.py` and `test_thermodynamics.py`

## Sources
- Mwelwa referenced kinematics function in his code.
