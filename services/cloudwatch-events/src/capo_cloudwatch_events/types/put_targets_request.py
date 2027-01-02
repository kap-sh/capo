"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#PutTargetsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.event_bus_name_or_arn
    import capo_cloudwatch_events.types.rule_name
    import capo_cloudwatch_events.types.target_list


class PutTargetsRequest(TypedDict, closed=True):
    rule: "capo_cloudwatch_events.types.rule_name.RuleName"
    """<p>The name of the rule.</p>"""
    event_bus_name: NotRequired[
        "capo_cloudwatch_events.types.event_bus_name_or_arn.EventBusNameOrArn"
    ]
    """<p>The name or ARN of the event bus associated with the rule. If you omit this, the default event bus is used.</p>"""
    targets: "capo_cloudwatch_events.types.target_list.TargetList"
    """<p>The targets to update or add to the rule.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PutTargetsRequest) -> dict:
    out: dict = {}
    out["Rule"] = value["rule"]
    if "event_bus_name" in value:
        out["EventBusName"] = value["event_bus_name"]
    import capo_cloudwatch_events.types.target_list

    out["Targets"] = capo_cloudwatch_events.types.target_list._serialize_aws_json_1_1(
        value["targets"]
    )
    return out
