#!/usr/bin/env python
# coding: utf-8

# In[1]:


import cv2
import numpy as np
import matplotlib.pyplot as plt


# In[2]:


def lsb_embed(image, secret_message):
    # convert the secret_message into bytes
    message_bytes = secret_message.encode()
    # find the 32-bit message length
    message_length = len(message_bytes).to_bytes(4, 'big')
    # combine the message_length and the message
    data = message_length + message_bytes

    # extract the individual bits from the message
    message_bits = np.unpackbits(np.frombuffer(data, dtype=np.uint8))

    # convert the image into a 1-dimensional array
    flat_image = image.copy().reshape(-1)

    # check the capacity
    if len(message_bits) > len(flat_image):
        raise ValueError("Message is large for the picture")

    # embed message into the image
    flat_image[:len(message_bits)] = ( flat_image[:len(message_bits)] & 254 ) | message_bits

    # return image to proper format
    stego_image = flat_image.reshape(image.shape)

    return stego_image


# In[17]:


# opencv implementation
def lsb_embed_opencv(image, secret_message):
    # convert the secret_message into bytes
    message_bytes = secret_message.encode()
    # find the 32-bit message length
    message_length = len(message_bytes).to_bytes(4, 'big')
    # combine the message_length and the message
    data = message_length + message_bytes

    # extract the individual bits from the message
    message_bits = np.unpackbits(np.frombuffer(data, dtype=np.uint8))

    # convert the image into a 1-dimensional array
    flat_image = image.copy().reshape(-1)

    # check the capacity
    if len(message_bits) > len(flat_image):
        raise ValueError("Message is large for the picture")

    mask = np.full(flat_image[:len(message_bits)].shape, 254, dtype=np.uint8)

    cleared_pixels = cv2.bitwise_and(flat_image[:len(message_bits)], mask)

    message_bits = message_bits.astype(np.uint8)

    modified_pixels = cv2.bitwise_or(cleared_pixels, message_bits)

    flat_image[:len(message_bits)]= modified_pixels

    # return image to proper format
    stego_image = flat_image.reshape(image.shape)

    return stego_image


# In[ ]:




