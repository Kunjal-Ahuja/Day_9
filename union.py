#A company is building AI Virtual Assistant
#It has to accept different inpuut format - text, image, audio

from typing import Union

def process_input(data: Union[str, bytes])-> None:
    if isinstance(data,str):
        print("Processing Text: ", data)
    elif isinstance(data, bytes):
        print("Processing Image/Audio Bytes: ", data)

process_input("Artificial Intelligence")

process_input(b'\x89PNG\r\n')

#Union - One variable can accept differetn data types
#89 - Non printable byte used to identify PNG image
#PNG - PNG Image
#\r Carriage return
#\n - new line
#isinstance - for checking the input type

