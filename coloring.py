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

light = np.array([200.0, 200.0, 100.0])

# Precompute dot product for each face
face_data = []
for face in mesh.faces: 
    v0 = mesh.vertices[face[0]] 
    v1 = mesh.vertices[face[1]]
    v2 = mesh.vertices[face[2]]
 
    # Face normal via cross product of two edges
    edge1 = v1 - v0
    edge2 = v2 - v0
    normal = np.cross(edge1, edge2)
    n_len = np.linalg.norm(normal)
    if n_len == 0:
        face_data.append((v0, v1, v2, 0.0))
        continue
    normal /= n_len
 
    # Vector from face centroid toward the light
    centroid = (v0 + v1 + v2) / 3.0
    to_light = light - centroid
    tl_len = np.linalg.norm(to_light)
    if tl_len == 0:
        face_data.append((v0, v1, v2, 0.0))
        continue
    to_light /= tl_len
 
    # Dot product: +1 = directly facing light, -1 = directly away
    dot = float(np.dot(normal, to_light))
    face_data.append((v0, v1, v2, dot))


# ---- Render function ----
def display():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()

    glTranslatef(0, 0, -200)

    glColor3f(1, 1, 1)

    glBegin(GL_TRIANGLES)
    
    for (v0, v1, v2, dot) in face_data:
        if dot > 0:
            # Facing toward light: blue, brighter = more directly lit
            glColor3f(0.0, 0.2 + 0.8 * dot, 1.0)
        else:
            # Facing away from light: red/orange, brighter = more directly away
            glColor3f(1.0, 0.2 + 0.8 * (-dot), 0.0)
        glVertex3f(*v0)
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


