"""Generated from Smithy shape ``com.amazonaws.cloudwatchevents#PutRuleResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatch_events.types.rule_arn


class PutRuleResponse(TypedDict, closed=True):
    rule_arn: NotRequired["capo_cloudwatch_events.types.rule_arn.RuleArn"]
    """<p>The Amazon Resource Name (ARN) of the rule.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PutRuleResponse:
    out: PutRuleResponse = {}  # type: ignore[typeddict-item]
    if data.get("RuleArn") is not None:
        out["rule_arn"] = data["RuleArn"]
    return out
