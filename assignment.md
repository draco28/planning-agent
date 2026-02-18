Hi Praveen,

Thank you for your time so far.

As part of the next steps in our hiring process for the AI Engineer role at Appknox, we’d like you to take up the following Technical Assignment (Round 1). This assignment is designed to evaluate your experience with AI systems, problem-solving approach, and ability to design and reason through real-world GenAI workflows.

Assignment: Planning Agent
Objective
Build a conversational planning agent that helps users create and refine plans through natural dialogue. The agent should be able to ask clarifying questions, generate structured plans, and update them based on user feedback.

What You Need to Build
1) Multi-turn Conversations
Your agent should be able to:

Handle extended conversations (10+ turns)

Ask clarifying questions when requests are ambiguous

Remember and reference previous context

Handle requirement changes and plan modifications smoothly

2) Plan Management
The agent should:

Create structured plans from user requirements

Edit plans based on user feedback

Track plan versions and changes

Display plans in a readable format

3) Context Management
You should implement:

Full conversation history tracking

Context compression when approaching token limits (simulate an 8K token limit)

Preservation of key details during compression

Tracking of user preferences/patterns over the conversation

4) Summarization
The agent should be able to:

Summarize the plan before presenting it

Summarize plan updates/changes after edits

Provide an executive summary of the overall conversation

5) User Interface
You may choose either:

CLI, or

Web interface (your preference)

Your UI should support:

Clear plan display

Plan changes/diff visibility while editing

Interactive Q&A for clarifications

Example Interaction (Reference)
You: I want to build a website
Agent: I'd be happy to help you create a plan! To get started, could you clarify:
       - What type of website? (e-commerce, blog, portfolio, etc.)
       - What's the main purpose?
       - Do you have a timeline in mind?

You: It's an e-commerce site for selling books
Agent: Great! I've created a plan for your e-commerce book store:

       Plan: E-commerce Book Store
       1. Set up hosting and domain
       2. Choose e-commerce platform
       3. Design product catalog
       4. Set up payment processing
       5. Implement shopping cart
       6. Launch and marketing

       Does this plan work for you? Would you like me to modify anything?

You: Add a step for inventory management
Agent: I've updated your plan to include inventory management:

       [Shows updated plan with new step]

       Here’s the revised plan. Anything else you'd like to change?
Technical Requirements
Use any LLM API/library of your choice:

OpenAI / Anthropic / local models, etc.

Plans should be structured (JSON / Markdown / structured text)

Must handle 10+ turns without losing context

Implement context compression that preserves important information

Maintain all conversation state appropriately

What We’ll Evaluate (Scoring)
Clarification Requests (20 points)

Plan Creation (20 points)

Plan Editing (20 points)

Context Management (20 points)

Summarization (10 points)

UI Implementation (10 points)

Deliverables
Please submit:

Complete agent implementation

UI implementation (CLI or Web)

README explaining:

Setup & run instructions

Dependencies

Design decisions

Requirements file (requirements.txt or equivalent)


Make sure you create an agent (not a predefined workflow). Agent can be part of the workflow
Use tools and structured output
Add tests and look for bugs
Follow coding standards and fix code quality issues
Deadline
📌 Please submit your assignment by 22nd Feb, EOD.

If you have any questions or need clarification, feel free to reply to this email.

Good luck!