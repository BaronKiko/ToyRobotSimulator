class ToyRobot:
    # Config Properties
    xSize: int = 5
    ySize: int = 5
    suppressReports: bool = False
    verboseOutput: bool = False

    # Current State
    placed: bool = False
    xPos: int = 0
    yPos: int = 0
    direction: int = 0 # Direction from 0-3 going clockwise with north being 0

    # Util methods
    def DirectionIntToString(self, direction: int) -> str:
        """Converts an directional integer to a command like string in upper case"""

        modDir = direction % 4
        dirMap = {
            0: "NORTH",
            1: "EAST",
            2: "SOUTH",
            3: "WEST",
        }

        return dirMap[modDir]


    def DirectionStringToInt(self, direction: str) -> int:
        """Converts a command string into a directional integer"""

        dirMap = {
            "NORTH": 0,
            "EAST":  1,
            "SOUTH": 2,
            "WEST":  3,
        }

        upperDir = direction.upper()
        if (upperDir not in dirMap):
            return -1
        
        return dirMap[upperDir]

    # Command methods
    def Place(self, command: "list[str]"):
        """Places the robot at a given position based on the provided command. Use through Process"""

        # Check they provided a second input to place
        if (len(command) < 2):
            if (self.verboseOutput):
                print("No arguments specified for placement command")
            return

        # Check the second input to place has at least 3 parameters for x, y, dir
        placeArgs = command[1].split(",")
        if (len(placeArgs) < 3):
            if (self.verboseOutput):
                print("Too few parameters to placement argument:", placeArgs)
            return
        
        # Parse parameters into ints
        newXPos = -1
        newYPos = -1

        try:
            newXPos = int(placeArgs[0])
        except ValueError:
            if (self.verboseOutput):
                print("Invalid X position provided for place command:", placeArgs[0])
            return

        try:
            newYPos = int(placeArgs[1])
        except ValueError:
            if (self.verboseOutput):
                print("Invalid Y position provided for place command:", placeArgs[1])
            return
        
        directionInt = self.DirectionStringToInt(placeArgs[2])
        if (directionInt < 0):
            if (self.verboseOutput):
                print("Invalid direction provided during place command:", placeArgs[2])
            return

        # Check new position is in bounds
        if ((newXPos < 0 or newXPos > self.xSize - 1) or (newYPos < 0 or newYPos > self.ySize - 1)):
            if (self.verboseOutput):
                print(f"Requested position out of bounds: ({newXPos},{newYPos})")
            return

        # Passed sanity checks, save result and mark robot as placed
        self.xPos = newXPos
        self.yPos = newYPos
        self.direction = directionInt
        self.placed = True

        if (self.verboseOutput):
            print(f"Placed at ({self.xPos},{self.yPos}) facing {self.DirectionIntToString(self.direction)}")
        return


    def Move(self, command: "list[str]"):
        """Moves the robot forward while ensuring it wont fall off the edge. Use through Process"""

        if (not self.placed):
            return

        # North/Up
        if (self.direction == 0):
            if (self.yPos < self.ySize - 1):
                self.yPos += 1
            if (self.verboseOutput):
                print(f"Moved north -> ({self.xPos},{self.yPos})")
        # East/Right
        elif (self.direction == 1):
            if (self.xPos < self.xSize - 1):
                self.xPos += 1
            if (self.verboseOutput):
                print(f"Moved east -> ({self.xPos},{self.yPos})")
        # South/Down
        elif (self.direction == 2):
            if (self.yPos > 0):
                self.yPos -= 1
            if (self.verboseOutput):
                print(f"Moved south -> ({self.xPos},{self.yPos})")
        # East/Left
        elif (self.direction == 3):
            if (self.xPos > 0):
                self.xPos -= 1
            if (self.verboseOutput):
                print(f"Moved east -> ({self.xPos},{self.yPos})")


    def Left(self, command: "list[str]"):
        """Turns the robot to the left. Use through Process"""

        if (self.placed):
            self.direction = (self.direction - 1) % 4
            if (self.verboseOutput):
                print(f"Turned left -> {self.DirectionIntToString(self.direction)}")
    

    def Right(self, command: "list[str]"):
        """Turns the robot to the right. Use through Process"""

        if (self.placed):
            self.direction = (self.direction + 1) % 4
            if (self.verboseOutput):
                print(f"Turned right -> {self.DirectionIntToString(self.direction)}")


    def Report(self, command: "list[str]") -> str:
        """Displays the current state of the robot and returns it for validation"""
        reportStr = "UNPLACED"
        if (self.placed):
            reportStr = f"{self.xPos},{self.yPos},{self.DirectionIntToString(self.direction)}"
    
        if (not self.suppressReports):
            print(reportStr)
        return reportStr


    def Process(self, command: str) -> str:
        """Processes a given command, read top of main for valid commands. If a report command was run it will return the report otherwise an empty string"""

        # Ignore empty commands
        if (command == ""):
            return ""

        commandMap = {
            "PLACE":  self.Place,
            "MOVE":   self.Move,
            "LEFT":   self.Left,
            "RIGHT":  self.Right,
            "REPORT": self.Report,
        }

        commandParts = command.split(" ")
        commandType = commandParts[0].upper() # Safe to index 0 here because we will always get at least 1 part and it wont be empty because of the check at the beginning of this method

        if (commandType not in commandMap):
            if (self.verboseOutput):
                print(f"Command not found: '{commandType}'. Skipping")
            return ""

        commandMethod = commandMap[commandType]
        commandResult = commandMethod(commandParts)
        if (isinstance(commandResult, str)):
            return commandResult
        
        return ""
