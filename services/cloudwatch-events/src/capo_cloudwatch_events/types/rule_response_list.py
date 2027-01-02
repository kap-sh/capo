"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#RuleResponseList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.rule

RuleResponseList: TypeAlias = list["capo_cloudwatch_events.types.rule.Rule"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> RuleResponseList:
    import capo_cloudwatch_events.types.rule

    out: RuleResponseList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cloudwatch_events.types.rule._deserialize_aws_json_1_1(item))
    return out
