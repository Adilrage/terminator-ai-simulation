import random
class Environment: 
    def __init__(self, width, height):
        self.width =  width
        self.height = height
        self.grid = [[0 for column in range(self.width)]for row in range(self.height)] 
        self.safe_zone = set()

    def obstacles_block(self, num_of_obstacles, occupied_position=None):
        if occupied_position is None:
            occupied_position = set()
        obstacles = set()
        while len(obstacles) < num_of_obstacles:
            column = random.randint(0, self.width - 1)
            row = random.randint(0, self.height - 1)
            position = (column, row)
            if position not in occupied_position and position not in self.safe_zone:
                obstacles.add(position)
        for column, row in obstacles:
            self.grid[row][column] = 1
        return obstacles

    def is_valid_position(self, column, row):
        if 0<= column < self.width and 0<= row < self.height:
            return True
        else:
            return False
    
    def spawn(self, occupied_position):
        while True:
            column = random.randint(0 , self.width -1)
            row = random.randint(0, self.height - 1)
            position = (column, row)
            if self.grid[row][column] == 0 and position not in occupied_position:
                return position

    def safe_zone_location(self, num_of_spawn, occupied_position):
        while len(self.safe_zone) < num_of_spawn:
            position = self.spawn(occupied_position | self.safe_zone)
            self.safe_zone.add(position)
            far_enough = all(max(
                abs(position[0] - column), 
                abs(position[1] - row) 
                )>=6
                for column, row in occupied_position
            )
            if far_enough:
                self.safe_zone.add(position)

    def line_of_sight(self,start, end):
        start_column, start_row = start
        end_column, end_row = end
        delta_column = abs(start_column - end_column)
        delta_row = abs(start_row - end_row)
        step_column = 1 if start_column < end_column else -1 
        step_row = 1 if start_row < end_row else -1 
        column = start_column
        row = start_row
        error = delta_column - delta_row

        while (column, row) != (end_column, end_row):
            double_error = error * 2
            if double_error > -delta_row:
                error -= delta_row
                column += step_column
        
            if double_error < delta_column:
                error += delta_column
                row += step_row
            if (column, row) == (end_column, end_row):
                break
            if self.grid[row][column] == 1:
                return False
        return True