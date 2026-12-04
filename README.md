# AOC26

A simple CLI application made in Python to generate solutions for Advent of Code 2026. The file structure of the project seperates
each day into its own folder in [src/aoc26](https://github.com/dillonshephard/aoc26/tree/main/src/aoc26) if you want to see the 
solutions.

### Installation
The application itself does not rely on any external packages, however [hatch](https://hatch.pypa.io/latest/), 
[mypy](https://mypy.readthedocs.io/en/stable/getting_started.html), [Ruff](https://docs.astral.sh/ruff/) and 
[pytest](https://docs.pytest.org/en/stable/) are required for building and testing. These can be installed using 
the instuctions in the links to their pages or on most systems with the command below (or using your python package 
manager of choice),

```
python -m pip install hatch mypy ruff pytest
```

You can then clone the [repo](https://github.com/dillonshephard/aoc26/tree/main) using,

```
git clone https://github.com/dillonshephard/aoc26.git
cd aoc26
```

Finally, you can either build and install the wheel using,

```
hatch build
python -m pip install dist/aoc26-0.1.0-py3-none-any.whl
```

Or use the defined hatch environments to run the project from source,

```
hatch shell
aoc26 ...
```

There are also hatch commands for type-checking, linting and testing,

```
hatch run cleanup
hatch run test:check
```

### Usage

The application only contains a single command,

```
aoc26 <inputs_path>
```

Where ```<inputs_path>``` is the path to a directory containing all of your inputs provided by the Advent of Code questions on
the site. The input files should be text files named ```day1.txt```, ```day2.txt``` etc. placed together in the directory. The 
application will generate solutions for both part 1 and part 2 of each question input provided and will skip any days that aren't 
included.

