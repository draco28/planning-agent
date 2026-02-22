from planning_agent.models import Step, Plan, Version

def test_create_step():
    step = Step(title="Step 1", description="Description 1")
    assert step.title == "Step 1"
    assert step.description == "Description 1"

def test_create_plan():
    plan = Plan(
        title="Plan 1", 
        context="Context 1", 
        steps=[Step(title="Step 1", 
        description="Description 1")], 
        key_decisions=["Decision 1"], 
        timeline=["Timeline 1"], 
        risks=["Risk 1"], 
        summary="Summary 1", 
        version=1)
    assert plan.title == "Plan 1"
    assert plan.context == "Context 1"
    assert plan.steps[0].title == "Step 1"
    assert plan.steps[0].description == "Description 1"
    assert plan.key_decisions[0] == "Decision 1"
    assert plan.timeline[0] == "Timeline 1"
    assert plan.risks[0] == "Risk 1"
    assert plan.summary == "Summary 1"
    assert plan.version == 1

def test_create_plan_optional_fields():
    plan = Plan(
        title="Plan 1", 
        context="Context 1", 
        steps=[Step(title="Step 1", 
        description="Description 1")], 
        key_decisions=None, 
        timeline=None, 
        risks=None, 
        summary="Summary 1", 
        version=1)
    assert plan.title == "Plan 1"
    assert plan.context == "Context 1"
    assert plan.steps[0].title == "Step 1"
    assert plan.steps[0].description == "Description 1"
    assert plan.key_decisions is None
    assert plan.timeline is None
    assert plan.risks is None
    assert plan.summary == "Summary 1"
    assert plan.version == 1

def test_plan_serialization():
    plan = Plan(
        title="Plan 1", 
        context="Context 1", 
        steps=[Step(title="Step 1", 
        description="Description 1")], 
        key_decisions=None, 
        timeline=None, 
        risks=None, 
        summary="Summary 1", 
        version=1)
    plan_json = plan.model_dump_json()
    plan_from_json = Plan.model_validate_json(plan_json)
    assert plan_from_json == plan