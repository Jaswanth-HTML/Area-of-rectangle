class rectangle():
    def __init__(self, l, w):
        self.length = l
        self.width = w

    def rectangleArea(self):
        return self.length * self.width
    
newRectangle = rectangle(12, 10)

print("Dimension of rectangle - Length : %d Width : %d" % (newRectangle.length, newRectangle.width))

print("Area of Rectangle:", newRectangle.rectangleArea())