from planning_agent.context import threshold_check, count_tokens

def test_count_tokens():
    messages = [{"role": "user", "content": "hello world"}]
    tokens = count_tokens(messages)
    assert tokens > 0

def test_count_tokens_skips_none():
    messages = [{"role": "assistant", "content": None}]
    tokens = count_tokens(messages)
    assert tokens == 0

def test_threshold_check_below():
    messages = [{"role": "user", "content": "short message"}]
    assert threshold_check(messages) == False

def test_threshold_check_above():
    messages = [{"role": "user", "content": "word " * 5000}]
    assert threshold_check(messages) == True