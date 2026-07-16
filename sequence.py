#RACE - Role, Action, Context, Expectation (Multiple Inputs/List of Inputs)

from typing import Sequence

def process_management(message: Sequence[str])-> None:
    print('Message Received')

    for m in message:
        print(m)

texts = [
    "Hello",
    "How are you?",
    "I'm fine, thank you",
    "Working with FastAPI"
]

text_tuple = (
    "Checking the input",
    'Tuple Input',
    "Working or not"
)

process_management(texts)
process_management(text_tuple)