from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import trimesh
import numpy as np

mesh = trimesh.load('cow.obj')
vertices = mesh.vertices

min_v = vertices.min(axis=0)
max_v = vertices.max(axis=0)

center = (min_v + max_v) / 2
scale = 2.0 / np.max(max_v - min_v)  

mesh.vertices = (vertices - center) * scale * 100

def transform_combine(vertices):
    theta = np.radians(90)

    Rx = np.array([
        [1,0,0],
        [0,np.cos(theta),-np.sin(theta)],
        [0,np.sin(theta),np.cos(theta)]
    ])

    translated = vertices + np.array([-100, 0, 0])
    rotated = translated @ Rx.T

    return rotated
mesh.vertices = transform_combine(mesh.vertices)

# ---- Render function ----
def display():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()

    glTranslatef(0, 0, -200)

    glColor3f(1, 1, 1)

    glBegin(GL_LINES)
    
    for face in mesh.faces:
        for i in range(3):
            v1 = mesh.vertices[face[i]]
            v2 = mesh.vertices[face[(i+1)%3]]

            glVertex3f(*v1)
            glVertex3f(*v2)
    glEnd()

    glutSwapBuffers()


# ---- Setup window ----
glutInit()
glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH)
glutInitWindowSize(800, 600)
glutCreateWindow(b"OBJ Wireframe")

glEnable(GL_DEPTH_TEST)
glClearColor(0.0, 0.0, 0.0, 1.0)

glMatrixMode(GL_PROJECTION)
glLoadIdentity()
gluPerspective(45, 800/600, 0.1, 5000)

glMatrixMode(GL_MODELVIEW)

glutDisplayFunc(display)
glutMainLoop()


