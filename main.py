import sys
import argparse
from typing import Tuple
from ToyRobot import *


# Interview test submission. Original requirements:
# • The application is a simulation of a toy robot moving on a square tabletop, of dimensions 5
#   units x 5 units.
# • There are no other obstructions on the table surface.
# • The robot is free to roam around the surface of the table, but must be prevented from falling to
#   destruction. Any movement that would result in the robot falling from the table must be
#   prevented, however further valid movement commands must still be allowed.
#
# The application should be able to read in any one of the following commands:
#  PLACE X,Y,F
#  MOVE
#  LEFT
#  RIGHT
#  REPORT
#
# • PLACE will put the toy robot on the table in position X,Y and facing NORTH, SOUTH, EAST or
#   WEST.
# • The origin (0,0) can be considered to be the SOUTH WEST most corner.
# • The first valid command to the robot is a PLACE command, after that, any sequence
#   of commands may be issued, in any order, including another PLACE command.
# • The application should discard all commands in the sequence until a valid PLACE command
#   has been executed.
# • MOVE will move the toy robot one unit forward in the direction it is currently facing.
# • LEFT and RIGHT will rotate the robot 90 degrees in the specified direction without changing the
#   position of the robot.
# • REPORT will announce the X,Y and F of the robot. This can be in any form, but standard output
#   is sufficient.
# • A robot that is not on the table should ignore the MOVE, LEFT, RIGHT and REPORT commands.
# • Input can be from a file, or from standard input, as the developer chooses.
# • Provide test data to exercise the application.
#
# Constraints:
# • The toy robot must not fall off the table during movement. This also includes the initial
# placement of the toy robot.
# • Any move that would cause the robot to fall must be ignored.

def Run(filePath: str, expectedResults: "list[str]", testSuite: bool = False, verbose: bool = False) -> Tuple[int, str]:
    """Runs a robot based on the provided file. Returns 0 on success, -1 for setup error, -2 when expected results don't match. Also returns error as a string or empty on no error"""

    # Load file
    commands: list[str] = []
    try:
        with open(filePath) as f:
            fileContents = f.read()
            commands = fileContents.splitlines()
    except FileNotFoundError:
        return (-1, f"Requested file not found: {filePath}")

    if (len(commands) == 0):
        return (-1, "Couldn't find any lines in target file, please check your input")

    # Setup robot
    robot: ToyRobot = ToyRobot()
    robot.suppressReports = testSuite
    robot.verboseOutput = verbose

    # Setup result tracking
    currentResultIndex = 0
    expectedResultCount = len(expectedResults)

    for command in commands:
        result = robot.Process(command)

        # If we have a new result we need to check it against the expected results
        if (result != ""):
            if (currentResultIndex < expectedResultCount):
                expecting = expectedResults[currentResultIndex]
                if (result.upper() != expecting.upper()):
                    return (-2, f"Result mismatch, expected '{expecting}' however got '{result}'")
            elif verbose:
                print(f"Got extra result: {result}")

            currentResultIndex += 1

    if (currentResultIndex > expectedResultCount):
        return (-2, f"Got more results than expected, expecting {expectedResultCount}")
    elif (currentResultIndex < expectedResultCount):
        return (-2, f"Got less results that expected, expecting {expectedResultCount} however only got {currentResultIndex}")

    # Success
    return (0, "")

def main() -> int:
    # Setup argument parsing
    parser = argparse.ArgumentParser(description="Toy Robot Simulation. When provided a file of input commands for a robot this program will simulate the robots movement and output the expected position with a report command.")
    parser.add_argument("file_path", nargs="?", type=str, help="The path to read the input commands from")
    parser.add_argument("result", nargs="*", help="The expected result from each report command in the original file in the format 'X,Y,DIRECTION' eg '1,2,NORTH', you can provide multiple if there are multiple report commands")
    parser.add_argument("--verbose", "-v", action="store_true", help="Prints verbose output")

    args = parser.parse_args()

    # If we were provided a file path we run it directly
    if (isinstance(args.file_path, str)):
        result = Run(args.file_path, args.result, verbose=args.verbose)
        if (result[0] != 0):
            print(f"Failed: {result[1]}")
        else:
            print("Passed")

        return result[0]
    else:
        print("Running test suite. Check --help for direct control")

        # Currently defined tests, if you want to add a new test you should add the required file in the tests folder as a txt file. Then register it here
        tests = [
            # Tests provided in original question
            ("0-0-west", ["0,0,WEST"]),
            ("0-1-north", ["0,1,NORTH"]),
            ("3-3-north", ["3,3,NORTH"]),

            # Extra tests
            # Extents just checks the board is the right size
            ["extents", ["4,4,EAST"]],

            # Corrupt makes sure it happily ignores bad commands
            ["corrupt", ["UNPLACED"]],

            # Spin makes sure we don't get an overflow when turning beyond 360 degrees, it also checks you can place the robot again mid run so it can test the both directions
            ["spin", ["0,0,NORTH", "4,4,WEST"]],

            # Bad placement checks for placing the robot out of bounds or with an invalid direction
            ["badplacement", ["UNPLACED", "UNPLACED", "UNPLACED", "UNPLACED", "UNPLACED", "UNPLACED", "0,0,NORTH", "3,3,EAST"]],

            # Loop start roughly in the centre facing south and moves an excessive number of times before turning right and repeating. It should report each corner. This should check the robot doesn't fall off the table
            ("loop", ["2,0,SOUTH", "0,0,WEST", "0,4,NORTH","4,4,EAST", "4,0,SOUTH"]),

            # Unplaced checks none of the commands respond badly if the robot is never placed
            ("unplaced", ["UNPLACED"]),
        ]

        for test in tests:
            result = Run(f"tests/{test[0]}.txt", test[1], True, args.verbose)
            if (result[0] == 0):
                print(f"Test {test[0]}: Passed")
            elif (result[0] == -1 or result[0] == -2):
                print(f"Test {test[0]}: Failed. {result[1]}")
            else:
                print(f"Test {test[0]}: Unknown response code {result[0]}")

            # If verbose print an extra line so the tests don't blend together
            if (args.verbose):
                print("")

        return 0


if __name__ == "__main__":
    sys.exit(main())
