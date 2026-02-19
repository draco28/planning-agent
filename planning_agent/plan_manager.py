def create_plan(**kwargs):
    return "Plan created"

def read_plan(**kwargs):
    return "Plan read"

def update_plan(**kwargs):
    return "Plan updated"

handler = {
    "create_plan": create_plan,
    "read_plan": read_plan,
    "update_plan": update_plan
}