from pyomo.environ import *

window_width, window_height = self.window.get_size()

vx_max = dynamics.vx_max
vy_max = dynamics.vy_max
u_max = dynamics.u_max

model = ConcreteModel()

#Variables
model.t = RangeSet(0,N)

model.x = Var(model.t, bounds=(0,window_width))
model.y = Var(model.t, bounds=(0,2*window_height))
model.vx = Var(model.t, bounds=(-vx_max, vx_max)) 
model.vy = Var(model.t, bounds=(-vy_max, vy_max))

model.u = Var(model.t, bounds=(-u_max, u_max))

#initial conditions
model.x[0].fix(x0)
model.y[0].fix(y0)
model.vx[0].fix(vx0)
model.vy[0].fix(vy0)

#platforms is  for p in Level.instance.platforms:
#Constraints

#1. agent can't go below/above the screen
def within_screen_y_rule(model):
    return 0 <= model.y <= window_height

#2. agent can't go far left/right the screen
def within_screen_x_rule(model):
    return 0 <= model.x <= window_width

#3. agent should stay alive
def agent_alive(model):
    return model.y <= 2*window_height

#4. Hits platform during fall
def hit_platform_rule(model, t):
    within_x_platform = (model.x > plat_x_left) and (model.x < plat_x_right)
    if model.vy < 0 and within_x_platform:
        loc_above = model.y >= plat_y_top
    return loc_above

#model.constraint1 = Constraint(rule=within_screen_x_rule)
#model.constraint2 = Constraint(rule=within_screen_y_rule)
#model.constraint3 = Constraint(rule=agent_alive)
model.constraint4 = Constraint(rule=hit_platform_rule)