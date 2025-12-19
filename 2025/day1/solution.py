#!/usr/bin/python3

from typing import TextIO

class Dial:
    def __init__(self, starting_position: int = 1) -> None:
        self.position = starting_position
        self.n_times_landed_at_zero = 0
        self.n_times_past_zero = 0
        self.n_zeros = 0

    def turn(self, direction: str, clicks: int) -> None:
        for _ in range(clicks):  # simulate each individual 'click'
            match direction:
                case 'L':
                    self.position = (self.position - 1) % 100
                case 'R':
                    self.position = (self.position + 1) % 100
            self.count_clicks_past_zero()
        self.update_zero_counts()

    def update_zero_counts(self) -> None:
        if self.position == 0:
            self.n_times_landed_at_zero += 1  # update count of 'landed on' 0
            self.n_times_past_zero -= 1  # remove count of 'past zero' if landed on 0 after full roation
        self.n_zeros = self.n_times_landed_at_zero + self.n_times_past_zero

    def count_clicks_past_zero(self):
        if self.position == 0:
            self.n_times_past_zero += 1  # counts EVERY time a click lands on 0 (during rotation, including final position)


class Solution:
    def __init__(self, dial: Dial) -> None:
        self.dial = dial
        print(f"Dial Starting Position: {self.dial.position}")

    def load_instrutions_file(self, file_name: str) -> None:
        with open(file_name, 'r') as instructions, open('results.txt', 'a') as self.results:
            self.results.write(f"Starting position: {self.dial.position}\n")
            self._read_instructions(instructions)
            self.results.write(f"The Number of times the Dial landed on 0 was: {self.dial.n_times_landed_at_zero}\n")
            self.results.write(f"The Number of times the Dial past 0 was: {self.dial.n_times_past_zero}\n")
            self.results.write(f"The Total Number of times the Dial pointed to 0 was: {self.dial.n_zeros}\n")

    def _read_instructions(self, instructions: TextIO) -> None:
        for instruction in instructions.readlines():
            instruction = instruction.strip()
            if not instruction:
                continue
            self._process_instruction(instruction)

    def _process_instruction(self, instruction: str) -> None:
        direction = instruction[0]
        clicks = int(instruction[1:])
        self.dial.turn(direction, clicks)
        self._write_to_results(instruction)

    def _write_to_results(self, instruction: str) -> None:
        msg = f"The dial is rotated {instruction} to point at {self.dial.position}.\n"
        self.results.write(msg)
        print(f"{msg}")

    def get_n_times_landed_at_zero(self):
        print(f"Dial has landed on 0 {self.dial.n_times_landed_at_zero} times.")

    def get_n_times_past_zero(self):
        print(f"Dial has past 0 {self.dial.n_times_past_zero} times.")

    def get_n_zeros(self):
        print(f"Dial has pointed to 0 {self.dial.n_zeros} times.")


def main():
    file = 'instructions.txt'
    dial = Dial(starting_position=50)

    solution = Solution(dial)
    solution.load_instrutions_file(file)
    solution.get_n_times_landed_at_zero()
    solution.get_n_times_past_zero()
    solution.get_n_zeros()

if __name__ == '__main__':
    main()
