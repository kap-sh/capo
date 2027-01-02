"""Generated from Smithy shape ``com.amazonaws.computeoptimizerautomation#ListAutomationEventStepsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_compute_optimizer_automation.types.automation_event_steps
    import capo_compute_optimizer_automation.types.next_token


class ListAutomationEventStepsResponse(TypedDict, closed=True):
    automation_event_steps: NotRequired[
        "capo_compute_optimizer_automation.types.automation_event_steps.AutomationEventSteps"
    ]
    """<p> The list of steps for the specified automation event. </p>"""
    next_token: NotRequired[
        "capo_compute_optimizer_automation.types.next_token.NextToken"
    ]
    """<p>A token used for pagination. If present, indicates there are more results available and can be used in subsequent requests.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListAutomationEventStepsResponse:
    out: ListAutomationEventStepsResponse = {}  # type: ignore[typeddict-item]
    if data.get("automationEventSteps") is not None:
        import capo_compute_optimizer_automation.types.automation_event_steps

        out["automation_event_steps"] = (
            capo_compute_optimizer_automation.types.automation_event_steps._deserialize_aws_json_1_0(
                data["automationEventSteps"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListAutomationEventStepsResponse:
    out: ListAutomationEventStepsResponse = {}  # type: ignore[typeddict-item]
    if data.get("automationEventSteps") is not None:
        import capo_compute_optimizer_automation.types.automation_event_steps

        out["automation_event_steps"] = (
            capo_compute_optimizer_automation.types.automation_event_steps._deserialize_cbor(
                data["automationEventSteps"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
