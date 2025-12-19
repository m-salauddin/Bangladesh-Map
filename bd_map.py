import turtle
import math

class Config:
    pixel_width = 4
    pixel_height = 12
    line_spacing = 15
    
   
    dot_size = 5
    dot_density = 4
    
    start_x = -350
    start_y = 300
    
    background_color = "#050505"
    color_outer = "#DA291C"    
    color_inner = "#006747"    
    
    center_radius = 90 
    
    center_x = -130 
    center_y = 60

    data_map = (
        "ED.GDAD.DLEB.COCC.CV.FS.HQ.JN.MP.Go.Cr.Cq.Cp.Fk.Jf.J`.I`.H`ID."
        "J^HE.K^FG.N[ABCG.L`CG.MTBT.MUCS.NTDBCBAJ.NUBBHI.OTMI.OROI.OGDCSI."
        "PE[I.RC[I.rBDB.rB.sB.tB"
    )

def setup_screen():
    screen = turtle.Screen()
    screen.title("Bangaldesh Map")
    screen.bgcolor(Config.background_color)
    
    screen.tracer(50) 
    
    pen = turtle.Turtle()
    pen.hideturtle()
    pen.penup()
    pen.speed(0) 
    return screen, pen

def get_color_based_on_position(t):
    dist = t.distance(Config.center_x, Config.center_y)
    
    if dist < Config.center_radius:
        return Config.color_inner
    else:
        return Config.color_outer

def draw_dotted_line(pen, distance):
    steps = int(distance / Config.dot_density)
    
    for _ in range(steps):
        current_color = get_color_based_on_position(pen)
        pen.dot(Config.dot_size, current_color)
        pen.fd(Config.dot_density)
    
    remaining = distance % Config.dot_density
    if remaining > 0:
        pen.fd(remaining)

def draw_segment_dots(pen, count, width, height):
    for _ in range(count):
        pen.rt(90)
        draw_dotted_line(pen, height)
        pen.lt(90)
        draw_dotted_line(pen, width)
        pen.lt(90)
        draw_dotted_line(pen, height)
        pen.rt(90)
        draw_dotted_line(pen, width)

def process_and_draw(pen):
    x, y = Config.start_x, Config.start_y
    pen.goto(x, y)
    
    switch = 0
    
    for char in Config.data_map:
        segment_len = ord(char) - 64
        
        if char == '.':
            y -= Config.line_spacing
            switch += 1
            pen.setpos(x, y)
        
        elif switch % 2 == 0:
            pen.penup()
            pen.fd(segment_len * Config.pixel_width * 2)
        
        else:
            draw_segment_dots(pen, segment_len, Config.pixel_width, Config.pixel_height)
            
        switch += 1

def main():
    screen, pen = setup_screen()
    
    print("Drawing started... Please wait as it draws dots.")
    process_and_draw(pen)
    
    screen.update()
    print("Drawing Finished!")
    turtle.done()

if __name__ == "__main__":
    main()