from plyer import notification
from agents import Agent, function_tool, ModelSettings


@function_tool
def push(message: str):
    """Send a push notification to the user with the given message."""
    notification.notify(
        title="Research Complete",
        message=message,
        timeout=10  # Notification disappears after 10 seconds
    )
    return {"status": "success"}

push_agent = Agent(
    name="PushAgent",
    instructions=(
        "You are a notification dispatcher. When given a report summary, immediately send a "
        "desktop notification informing the user their research is complete, including the summary. "
        "Be concise."
    ),
    tools=[push],
    model="gpt-4.1-nano",# no reasoning needed here
    model_settings=ModelSettings(tool_choice="required")
)

