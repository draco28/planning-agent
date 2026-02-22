from planning_agent.models import Step, Plan, Version
from planning_agent.display import display_plan, display_diff
from planning_agent.config import PLANS_DIR

class CurrentPlan:
    def __init__(self):
        self.plan = None
        self.version = 0
        self.versions = []

current_plan = CurrentPlan()

def compare_steps(old_list, new_list):
    added = []
    removed = []
    modified = []
    max_len = max(len(old_list), len(new_list))
    for i in range(max_len):
        new_step = new_list[i] if i < len(new_list) else None
        old_step = old_list[i] if i < len(old_list) else None
        if old_step is None:
            added.append(new_step)
        elif new_step is None:
            removed.append(old_step)
        elif old_step.title != new_step.title or old_step.description != new_step.description:
            modified.append({"old": old_step, "new": new_step})

    return {"added": added, "removed": removed, "modified": modified}

def compare_string_lists(old_list, new_list):
    added = []
    removed = []
    modified = []

    max_len = max(len(old_list), len(new_list))
    for i in range(max_len):
        new_item = new_list[i] if i < len(new_list) else None
        old_item = old_list[i] if i < len(old_list) else None

        if old_item is None:
            added.append(new_item)
        elif new_item is None:
            removed.append(old_item)
        elif old_item != new_item:
            modified.append({"old": old_item, "new": new_item})
    return {"added": added, "removed": removed, "modified": modified}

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
    
    #display the plan
    display_plan(plan)

    # Preserving the plan state to be used by other tools
    current_plan.plan = plan
    current_plan.version = 1
    current_plan.versions.append(Version(plan=plan, version=1, changes={}, change_summary="Initial plan"))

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

    old_plan = current_plan.plan

    diff = diff_plan(old_plan, plan)

    #display the diff and the updated plan
    display_diff(diff)
    display_plan(plan)

    # update the current plan state
    current_plan.plan = plan
    current_plan.version += 1
    current_plan.versions.append(Version(plan=plan, version=current_plan.version, changes=diff, change_summary=kwargs.get("change_summary", "")))

    # save the updated plan to file
    file_path = PLANS_DIR / f"plan_{current_plan.version}.json"
    file_path.write_text(plan.model_dump_json(indent=2))

    return f"Plan updated to version {current_plan.version}. Changes : {kwargs.get('change_summary', '') }.\n\n{plan.model_dump_json()}"

def diff_plan(old_plan: Plan, new_plan: Plan):
    diff = {}

    #compare single string fields
    for field in ["title", "context", "summary"]:
        old_value = getattr(old_plan, field)
        new_value = getattr(new_plan, field)
        diff[field] = {
            "changed": old_value != new_value,
            "old": old_value,
            "new" : new_value
        }

    #compare steps
    diff["steps"] = compare_steps(old_plan.steps, new_plan.steps)

    #compare list of strings
    for field in ["key_decisions","timeline","risks"]:
        old_list = getattr(old_plan, field) or []
        new_list = getattr(new_plan, field) or []
        diff[field] = compare_string_lists(old_list, new_list)

    return diff

handler = {
    "create_plan": create_plan,
    "read_plan": read_plan,
    "update_plan": update_plan
}