from planning_agent.models import Step, Plan
from planning_agent.plan_manager import compare_steps, compare_string_lists, diff_plan

def test_compare_steps_added():
    old_list = [Step(title="Step 1", description="Description 1"), Step(title="Step 2", description="Description 2")]
    new_list = [Step(title="Step 1", description="Description 1"), Step(title="Step 2", description="Description 2"), Step(title="Step 3", description="Description 3")]
    results = compare_steps(old_list, new_list)
    assert results["added"] == [Step(title="Step 3", description="Description 3")]
    assert results["removed"] == []
    assert results["modified"] == []

def test_compare_steps_removed():
    old_list = [Step(title="Step 1", description="Description 1"), Step(title="Step 2", description="Description 2"), Step(title="Step 3", description="Description 3")]
    new_list = [Step(title="Step 1", description="Description 1"),Step(title="Step 2", description="Description 2")]
    results = compare_steps(old_list, new_list)
    assert results["added"] == []
    assert results["removed"] == [Step(title="Step 3", description="Description 3")]
    assert results["modified"] == []

def test_compare_steps_modified():
    old_list = [Step(title="step 1", description="Decription 1"), Step(title="Step 2", description="Description 2"), Step(title="Step 3", description="Description 3")]
    new_list = [Step(title="step 1", description="Decription 1"), Step(title="Step 2", description="Description 2"), Step(title="Step 3", description="Description 3 modified")]
    results = compare_steps(old_list, new_list)
    assert results["added"] == []
    assert results["removed"] == []
    assert results["modified"][0]["new"] == Step(title="Step 3", description="Description 3 modified")

def test_compare_string_lists():
    old_list = ["Decision 1", "Decision 2"]
    new_list = ["Decision 1", "Decision 2", "Decision 3"]
    results = compare_string_lists(old_list, new_list)
    assert results["added"] == ["Decision 3"]
    assert results["removed"] == []
    assert results["modified"] == []

def test_diff_plan():
    old_plan = Plan(title="Plan 1", context="Context 1", steps=[Step(title="Step 1", description="Description 1")], key_decisions=["Decision 1"], timeline=["Timeline 1"], risks=["Risk 1"], summary="Summary 1", version=1)
    new_plan = Plan(title="Plan 1", context="Context 1", steps=[Step(title="Step 1", description="Description 1")], key_decisions=["Decision 1"], timeline=["Timeline 1"], risks=["Risk 1"], summary="Summary 1", version=2)
    results = diff_plan(old_plan, new_plan)
    assert results["title"]["changed"] == False
    assert results["context"]["changed"] == False
    assert results["steps"]["added"] == []
    assert results["steps"]["removed"] == []
    assert results["steps"]["modified"] == []