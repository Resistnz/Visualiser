#version 330

in vec2 uv;

out vec4 fragColor;

uniform float time;

void main() {
    // Simple animated colour waves
    float r = 0.5 + 0.5 * sin(time + uv.x * 10.0);
    float g = 0.5 + 0.5 * -cos(time + uv.y * 10.0 + 2.0);
    float b = 0.5 + 0.5 * sin(-time + (uv.x+uv.y) * 10.0 + 4.0);
    
    fragColor = vec4(r, g, b, 1.0);
}