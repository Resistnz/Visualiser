import glfw
import moderngl
import time
import numpy as np
from dataclasses import dataclass

class Renderer():
    @dataclass
    class Shader:
        name: str
        program: moderngl.Program
        vao: moderngl.VertexArray

    def __init__(self):
        if not glfw.init():
            raise RuntimeError("GLFW init failed")

        # Initialise the window
        self.window = glfw.create_window(1280, 720, "Shader", None, None)
        glfw.make_context_current(self.window)

        self.ctx = moderngl.create_context()

        # List of shaders currently being rendered
        self.shaders : list[Renderer.Shader] = [] 

        self.initialise_background()

    # Begin actually rendering
    def Start(self) -> None:
        self.startTime = time.time()

        while not glfw.window_should_close(self.window):
            self.update()

        glfw.terminate()

    def load_shader(self, path) -> str:
        with open("shaders/" + path, 'r') as file:
            return file.read()
        
    def initialise_background(self) -> None:
        program = self.ctx.program(
            vertex_shader=self.load_shader("colour_bg.vert.glsl"),
            fragment_shader=self.load_shader("colour_bg.frag.glsl"))

        # Vertices for each corner of the screen
        vertices = np.array([
            -1.0, -1.0,
            1.0, -1.0,
            -1.0,  1.0,
            1.0,  1.0
        ], dtype='f4')

        vbo = self.ctx.buffer(vertices.tobytes())
        vao = self.ctx.simple_vertex_array(program, vbo, 'in_vert')

        # Add this to our list of shaders
        shaderObj = Renderer.Shader(name="bg", program=program, vao=vao)
        self.shaders.append(shaderObj)
        
    def update(self) -> None:
        now = time.time() - self.startTime
        self.ctx.clear(0.0, 0.0, 0.0)

        for shader in self.shaders:
            shader.program['time'] = now
            shader.vao.render(moderngl.TRIANGLE_STRIP)

        glfw.swap_buffers(self.window)
        glfw.poll_events()

renderer = Renderer()
renderer.Start()