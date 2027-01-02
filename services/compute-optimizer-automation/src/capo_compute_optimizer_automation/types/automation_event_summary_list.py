"""Generated from Smithy shape ``com.amazonaws.computeoptimizerautomation#AutomationEventSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer_automation.types.automation_event_summary

AutomationEventSummaryList: TypeAlias = list[
    "capo_compute_optimizer_automation.types.automation_event_summary.AutomationEventSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> AutomationEventSummaryList:
    import capo_compute_optimizer_automation.types.automation_event_summary

    out: AutomationEventSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer_automation.types.automation_event_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> AutomationEventSummaryList:
    import capo_compute_optimizer_automation.types.automation_event_summary

    out: AutomationEventSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer_automation.types.automation_event_summary._deserialize_cbor(
                item
            )
        )
    return out
