class ReceiversManager:
    def __init__(self):
        self.receivers = []
        with open("Input/Names/invited_names.txt") as f:
            file_lines = f.readlines()

            for line in file_lines:
                name = self.extract_name_from_line(line)
                self.receivers.append(name)

    def extract_name_from_line(self, line):
        return line.strip("\n")