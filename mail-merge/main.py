#TODO: Create a letter using starting_letter.txt
from letter import Letter
from receivers_manager import ReceiversManager

receivers_manager =ReceiversManager()

for receiver in receivers_manager.receivers:
    new_letter = Letter(receiver)
    new_letter.save_letter()