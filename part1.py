# Python 2.x syntax
import numpy as np
from PIL import Image

class Model(object):
    def __init__(self):
        self.points = []
    
    def set_array(self, a):
        self.points = a
        return "Array is initialized!"

    def get_3d_coordinate(self, index):
        return self.points[index]

    def get_2d_coordinate(self, index):
        return (self.points[index])[0:2]


#PIL
# Square
def new_square():
    img = Image.new('L', (1000, 1000))
    pix = img.load()
    for j in range(200,400):
        for k in range(400,600):
            pix[j, k] = 255
    img.save('sqr.png')
    return img

# Rabbit
def new_image(array):
    img = Image.new('L', (1000, 1000))
    pix = img.load()

    for j in array:
            pix[j[0]*3000+400, -j[1]*3000+500 ]= 255
            pix[-j[1]*3000+700, -j[2]*3000+700 ]= 255
    img.save('rabbit.png')
    img.show()
    return img


m = Model()
f = open("file.obj","r")
a = np.empty((0, 3), dtype = np.float32)

if f.mode == 'r':
    data = f.readlines()
for line in data: #Strings from file
    sublines = line.split(' ') #Array of smaller lines - v and numbers
    if sublines[0] == 'v':
        #2d array
        b = np.array([[float(sublines[1]), float(sublines[2]), float(sublines[3])]])
        a = np.append(a, b, axis = 0)
m.set_array(a)
print(m.points)

new_image(m.points)
pass 