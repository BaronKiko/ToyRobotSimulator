# Toy Robot Simulation
This was written as part of an interview test, the details of the exercise are included in main. This took roughly 1 hour to get working and another hour or so cleaning it up into production quality code with comments, extra tests and a nicer command like interface for a test suit. Python isn't my optimal language so I may have missed a few python specific tricks.

No external libraries were used so you shouldn't need a venv or similar. Tested on 3.8 with basic pyright enabled, however it's generally very simple python so it should work on most 3.x versions.

To run the in-built test suite simply call main.py without any arguments (add -v to get verbose output of the tests). If you want to run a specific test please refer to the help output (-h or --help) for details however a basic example of a multi-output test would be:
`python main.py tests/spin.txt 0,0,NORTH 4,4,WEST`

The tests provided can be found in the tests directory. A basic explainer of their purposes can be found below with more detail on the expect outputs found in the test registration block of main (line 111 at time of writing):

- 0-0-west: Example from test
- 0-1-north: Example from test
- 3-3-north: Example from test
- extents: Checks the board is the right size
- corrupt: Makes sure it happily ignores bad commands
- spin: Makes sure we don't get an overflow when turning beyond 360 degrees, it also checks you can place the robot again mid run so it can test the both directions
- badplacement: Checks for placing the robot out of bounds or with an invalid direction
- loop: Starts roughly in the centre facing south and moves an excessive number of times before turning right and repeating. It should report each corner. This should check the robot doesn't fall off the table
- unplaced: Checks none of the commands respond badly if the robot is never placed