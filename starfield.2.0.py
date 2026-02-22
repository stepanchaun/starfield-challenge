from numpy import interp
import py5

speed_x = 3
speed_y = 2
speed_z = 1

max_size = 8
base_r = 8
clip = (base_r + max_size)//2

min_speed = -10
max_speed = 10
speed_step = 0.001

class Star:
    def __init__(self):
        # color
        self.r = py5.random(255)
        self.g = py5.random(255)
        self.b = py5.random(255)
        # size        
        self.size = py5.random(1, max_size)
        # initial position
        self.x = py5.random(-py5.width/2, py5.width/2)
        self.y = py5.random(-py5.height/2, py5.height/2)
        self.z = py5.random(py5.height/3, py5.height/2)
        self.px = self.x
        self.py = self.y
        self.pz = self.z

    def update(self):
        global speed_x, speed_y, speed_z

        if py5.is_key_pressed:
            # Z speed control
            if py5.key == 'q':
                speed_x+=speed_step
            elif py5.key == 'a':
                speed_x-=speed_step
            elif py5.key == 'z':
                speed_x = 0.0

            elif py5.key == 'w':
                speed_y+=speed_step
            elif py5.key == 's':
                speed_y-=speed_step
            elif py5.key == 'x':
                speed_y = 0.0

            elif py5.key == 'e':
                speed_z+=speed_step
            elif py5.key == 'd':
                speed_z-=speed_step
            elif py5.key == 'c':
                speed_z = 0.0

            speed_x = py5.constrain(speed_x, min_speed, max_speed)
            speed_y = py5.constrain(speed_y, min_speed, max_speed)
            speed_z = py5.constrain(speed_z, min_speed, max_speed)

        self.x += speed_x
        self.y += speed_y
        self.z -= speed_z
        if self.z < 1 or self.z > py5.height/2 or self.x > py5.width/2 or self.x < -py5.width/2 or self.y > py5.height/2 or self.y < -py5.height/2:
            self.__init__()

    def show(self):
        sx = interp(self.x / self.z, [-1, 1], [-py5.width/2-clip, py5.width/2+clip])
        sy = interp(self.y / self.z, [-1, 1], [-py5.height/2-clip, py5.height/2+clip])
        r = interp(self.z, [0, py5.height/2], [base_r+self.size, 0])
        py5.fill(self.r , self.g , self.b)
        py5.no_stroke()
        py5.circle(sx, sy, r)

        px = interp(self.px / self.pz, [-1, 1], [-py5.width/2-clip, py5.width/2+clip])
        py = interp(self.py / self.pz, [-1, 1], [-py5.height/2-clip, py5.height/2+clip])
        py5.stroke(self.r , self.g , self.b)
        py5.line(px, py, sx, sy)
        self.px = self.x
        self.py = self.y
        self.pz = self.z

stars = []

def setup():
    py5.size(600, 600)
    for i in range(200):
        #stars.append(Star(py5.random(1, 5)))
        stars.append(Star())

def draw():
    py5.background(0)
    py5.translate(py5.width//2, py5.height//2)
    for star in stars:
        star.update()
        star.show()

py5.run_sketch()