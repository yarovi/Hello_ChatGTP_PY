# This is a sample Python script.

# Press Mayús+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.
from consumer import get_story

def print_hi(name):
    # Use a breakpoint in the code line below to debug your script.
    print(f'Hi, {name}')  # Press Ctrl+F8 to toggle the breakpoint.
    prompt = "Dame una historia infantil donde un niño sea ayudado por una IA."
    story = get_story(prompt)
    print("\n--- Historia generada ---\n")
    print(story)

# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    print_hi('Yasmani')

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
