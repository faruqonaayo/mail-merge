class Letter:
    def __init__(self, to):
        with open("Input\\Letters\\starting_letter.txt") as template:
            self.template = template.readlines()
        self.to = to
        self.insert_receiver()

    def insert_receiver(self):
        first_line = self.template[0]
        new_first_line = first_line.replace("[name]", self.to)
        self.template[0] = new_first_line

    def save_letter(self):
        with open(f"Output/ReadyToSend/letter_for_{self.to}.txt", "w") as file:
            for line in self.template:
                file.write(line)