from langgraph.graph import StateGraph,START,END
from typing import TypedDict,Literal


class AlertState(TypedDict):
    alert_message : str
    severity : Literal["HIGH" , "LOW"]
    suggested_fix : str

def classify_alert(state : AlertState):
    alert_message = state["alert_message"].lower()

    if "timeout" in alert_message or "crash" in alert_message:
        severity = "HIGH"
    else:
        severity = "LOW"

    return {
        "severity" : severity
    }

def suggest_fix(state: AlertState):

    fixes = {
        "HIGH" : "Page on-call engineer and restart the affected service.",
        "LOW" : "Log the warning and monitor metrics for 15 minutes."
    }

    return {
        "suggested_fix" : fixes.get(state["severity"] , "Unknown severity. Manual investigation required.")
    }

workflow = StateGraph(AlertState)

workflow.add_node("classify" , classify_alert)
workflow.add_node("fix" , suggest_fix)

workflow.add_edge(START , "classify")
workflow.add_edge("classify" , "fix")
workflow.add_edge("fix" , END)

app = workflow.compile()

if __name__ == "__main__":
    response = app.invoke({"alert_message": "Cache miss rate slightly elevated"})
    print(response)



