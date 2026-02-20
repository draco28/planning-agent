from planning_agent.models import Step, Plan, Version

from planning_agent.config import PLANS_DIR

class CurrentPlan:
    def __init__(self):
        self.plan = None
        self.version = 0
        self.versions = []

current_plan = CurrentPlan()

def create_plan(**kwargs):


    steps = [Step(**step_dict) for step_dict in kwargs["steps"]]
    

    plan = Plan(
        title= kwargs["title"],
        context= kwargs["context"],
        steps= steps,
        key_decisions= kwargs.get("key_decisions"),
        timeline= kwargs.get("timeline"),
        risks= kwargs.get("risks"),
        summary= kwargs.get("summary"),
        version= 1
    )
    
    # Preserving the plan state to be used by other tools
    current_plan.plan = plan
    current_plan.version = 1
    current_plan.versions.append(Version(plan=plan, version=1, changes=[], change_summary="Initial plan"))

    # Save plan to file
    PLANS_DIR.mkdir(parents=True, exist_ok=True)
    file_path = PLANS_DIR / f"plan_{current_plan.version}.json"
    file_path.write_text(plan.model_dump_json(indent=2))

    return plan.model_dump_json()

def read_plan(**kwargs):
    if current_plan.plan is None:
        return "No plan exists yet"
    return current_plan.plan.model_dump_json()

def update_plan(**kwargs):
    # new updated plan construction
    
    steps = [
        Step(**step_dict) for step_dict in kwargs["steps"]
    ]

    plan = Plan(
        title= kwargs["title"],
        context= kwargs["context"],
        steps= steps,
        key_decisions= kwargs.get("key_decisions"),
        timeline= kwargs.get("timeline"),
        risks= kwargs.get("risks"),
        summary= kwargs.get("summary"),
        version= current_plan.version + 1
    )
    # update the current plan state
    current_plan.plan = plan
    current_plan.version += 1
    current_plan.versions.append(Version(plan=plan, version=current_plan.version, changes=[], change_summary=kwargs.get("change_summary", "")))

    # save the updated plan to file
    file_path = PLANS_DIR / f"plan_{current_plan.version}.json"
    file_path.write_text(plan.model_dump_json(indent=2))

    return f"Plan updated to version {current_plan.version}. Changes : {kwargs.get('change_summary', '') }.\n\n{plan.model_dump_json()}"

handler = {
    "create_plan": create_plan,
    "read_plan": read_plan,
    "update_plan": update_plan
}