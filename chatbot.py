#AI Chatbot receiving multiple inputs- union, sequence

from typing import Union, Sequence

InputData = Union[str, bytes]

def chatbots(inputs: Sequence[InputData]):
    for item in inputs:
        if isinstance(item, str):
            print("User Text: ", item)
        else:
            print("Image Uploaded: (",len(item), "bytes)") #4 bytes

conversation = (
    "Hi",
    "Show me nearby restaurants",
    #b'\x89PNG', -4 bytes
    b'\xff\xd8\xff', #-3 bytes -jpeg
    "Explain this image"
)

chatbots(conversation)