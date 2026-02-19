from planning_agent.plan_manager import handler

tools = [
    {
        "type": "function",
        "function": {
            "name": "create_plan",
            "description": "Create a new plan with detailed steps, decisions, timeline, and risk assessment",
            "parameters": {
                "type": "object",
                "properties": {
                    "title": {
                        "type": "string",
                        "description": "Clear, specific name for the plan"
                    },
                    "context": {
                        "type": "string",
                        "description": "Background information and why this plan exists, including constraints, motivations and relevant context gathered from the user"
                    },
                    "steps": {
                        "type": "array",
                        "description": "Detailed, actionable steps with clear descriptions",
                        "items": {
                            "type": "object",
                            "properties": {
                                "title": {
                                    "type": "string",
                                    "description": "Title of the step"
                                },
                                "description": {
                                    "type": "string",
                                    "description": "Detailed description of what this step involves"
                                }
                            },
                            "required": ["title", "description"]
                        }
                    },
                    "key_decisions": {
                        "type": "array",
                        "description": "Important choices that were made or need to be made",
                        "items": {
                            "type": "string"
                        }
                    },
                    "timeline": {
                        "type": "array",
                        "description": "Specific dates or durations for steps/milestones",
                        "items": {
                            "type": "string"
                        }
                    },
                    "risks": {
                        "type": "array",
                        "description": "Potential obstacles and mitigation strategies",
                        "items": {
                            "type": "string"
                        }
                    },
                    "summary": {
                        "type": "string",
                        "description": "Concise overview of the entire plan"
                    }
                },
                "required": ["title", "context", "steps", "summary"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "update_plan",
            "description": "Modify an existing plan based on user feedback. Always read_plan first to understand current state before applying targeted updates.",
            "parameters": {
                "type": "object",
                "properties": {
                    "title": {
                        "type": "string",
                        "description": "Clear, specific name for the plan. Update only if the plan's core focus has changed."
                    },
                    "context": {
                        "type": "string",
                        "description": "Background information including constraints, motivations, budget, team size, and relevant context. Update when new information affects planning assumptions."
                    },
                    "steps": {
                        "type": "array",
                        "description": "Complete list of actionable steps. Include all steps (modified and unmodified) as this replaces the existing steps entirely.",
                        "items": {
                            "type": "object",
                            "properties": {
                                "title": {
                                    "type": "string",
                                    "description": "Concise, action-oriented title for the step (e.g., 'Requirements gathering and platform selection')"
                                },
                                "description": {
                                    "type": "string",
                                    "description": "Detailed explanation of what this step involves, including specific tasks, deliverables, and success criteria"
                                }
                            },
                            "required": ["title", "description"]
                        }
                    },
                    "key_decisions": {
                        "type": "array",
                        "description": "Important choices made or pending, with rationale (e.g., 'Platform choice: Shopify selected for lower maintenance overhead')",
                        "items": {
                            "type": "string"
                        }
                    },
                    "timeline": {
                        "type": "array",
                        "description": "Specific dates, durations, or milestones in chronological order (e.g., 'Week 1-2: Requirements and platform selection')",
                        "items": {
                            "type": "string"
                        }
                    },
                    "risks": {
                        "type": "array",
                        "description": "Potential obstacles paired with mitigation strategies (e.g., 'Payment integration delays - mitigation: start integration early')",
                        "items": {
                            "type": "string"
                        }
                    },
                    "summary": {
                        "type": "string",
                        "description": "One to two sentence overview capturing the plan's goal, approach, key constraints, and expected outcome"
                    },
                    "change_summary": {
                        "type": "string",
                        "description": "Concise description of what was modified in this update and why (e.g., 'Extended timeline by 2 weeks per user request for additional testing phase')"
                    }
                },
                "required": ["title", "context", "steps", "summary", "change_summary"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "read_plan",
            "description": "Retrieve a plan by its title",
            "parameters": {
                "type": "object",
                "properties": {}
            }
        }
    }
]

def execute_tool(tool_name: str, tool_args: dict):
    result = handler[tool_name](**tool_args)
    return result

