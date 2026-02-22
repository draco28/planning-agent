from planning_agent.models import Plan

from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from rich import box

console = Console()

def display_plan(plan: Plan):
    content = Text()

    # Context
    content.append("Context: ",style="bold")
    content.append(f"{plan.context}\n\n")

    # Steps
    content.append("Steps:\n",style="bold")
    for i, step in enumerate(plan.steps, 1):                                                                                                                            
          content.append(f"  {i}. {step.title}", style="cyan")                                                                                                            
          content.append(f" - {step.description}\n")                                                                                                                      
                                                                                                                                                                          
    # Key decisions (if any)                                                                                                                                            
    if plan.key_decisions:                                                                                                                                              
          content.append("\nKey Decisions:\n", style="bold")                                                                                                              
          for decision in plan.key_decisions:                                                                                                                             
              content.append(f"  • {decision}\n")                                                                                                                         
                                                                                                                                                                          
    # Timeline (if any)                                                                                                                                                 
    if plan.timeline:                                                                                                                                                   
          content.append("\nTimeline:\n", style="bold")                                                                                                                   
          for item in plan.timeline:                                                                                                                                      
              content.append(f"  • {item}\n")                                                                                                                             
                                                                                                                                                                          
    # Risks (if any)                                                                                                                                                    
    if plan.risks:                                                                                                                                                      
          content.append("\nRisks:\n", style="bold")                                                                                                                      
          for risk in plan.risks:                                                                                                                                         
              content.append(f"  • {risk}\n", style="red")                                                                                                                
                                                                                                                                                                          
    # Summary                                                                                                                                                           
    content.append("\nSummary: ", style="bold")                                                                                                                         
    content.append(plan.summary)                                                                                                                                        
                                                                                                                                                                          
    # Wrap in panel                                                                                                                                                     
    panel = Panel(                                                                                                                                                      
          content,                                                                                                                                                        
          title=f"[bold]{plan.title}[/bold] (v{plan.version})",                                                                                                           
          box=box.ROUNDED                                                                                                                                                 
    )                                                                                                                                                                   
    console.print(panel)

def display_diff(diff: dict):                                                                                                                                                
    content = Text()                                                                                                                                                    
    content.append("Changes:\n\n", style="bold underline")                                                                                                              
                                                                                                                                                                          
    has_changes = False                                                                                                                                       
                                                                                                                                                                          
    # String fields (title, context, summary)                                                                                                                           
    for field in ["title", "context", "summary"]:                                                                                                                       
        if diff[field]["changed"]:                                                                                                                                      
            has_changes = True                                                                                                                                          
            content.append(f"{field.capitalize()}:\n", style="bold")                                                                                                    
            content.append(f"  - {diff[field]['old']}\n", style="red")                                                                                                  
            content.append(f"  + {diff[field]['new']}\n\n", style="green")                                                                                              
                                                                                                                                                                          
    # List fields (steps, key_decisions, risks, timeline)                                                                                                               
    for field in ["steps", "key_decisions", "risks", "timeline"]:                                                                                                       
        field_diff = diff[field]                                                                                                                                        
        field_has_changes = field_diff["added"] or field_diff["removed"] or field_diff["modified"]                                                                      
                                                                                                                                                                          
        if field_has_changes:                                                                                                                                           
            has_changes = True                                                                                                                                          
            content.append(f"{field.replace('_', ' ').title()}:\n", style="bold")                                                                                       
                                                                                                                                                                          
            # Added items                                                                                                                                               
            for item in field_diff["added"]:                                                                                                                            
                if field == "steps":                                                                                                                                    
                    content.append(f"  + {item.title}: {item.description}\n", style="green")                                                                            
                else:                                                                                                                                                   
                    content.append(f"  + {item}\n", style="green")                                                                                                      
                                                                                                                                                                          
            # Removed items                                                                                                                                             
            for item in field_diff["removed"]:                                                                                                                          
                if field == "steps":                                                                                                                                    
                    content.append(f"  - {item.title}: {item.description}\n", style="red")                                                                              
                else:                                                                                                                                                   
                    content.append(f"  - {item}\n", style="red")                                                                                                        
                                                                                                                                                                          
            # Modified items                                                                                                                                            
            for mod in field_diff["modified"]:                                                                                                                          
                if field == "steps":                                                                                                                                    
                    content.append(f"  ~ {mod['old'].title} → {mod['new'].title}\n", style="yellow")                                                                    
                else:                                                                                                                                                   
                    content.append(f"  ~ {mod['old']} → {mod['new']}\n", style="yellow")                                                                                
                                                                                                                                                                          
            content.append("\n")                                                                                                                                        
                                                                                                                                                                          
    if not has_changes:                                                                                                                                                 
        content.append("No changes detected.", style="dim")                                                                                                             
                                                                                                                                                                          
    panel = Panel(content, title="[bold]Plan Diff[/bold]", box=box.ROUNDED)                                                                                             
    console.print(panel) 