"""Generated from Smithy shape ``com.amazonaws.wafregional#ExcludedRule``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_waf_regional.types.resource_id


class ExcludedRule(TypedDict, closed=True):
    rule_id: "capo_waf_regional.types.resource_id.ResourceId"
    """<p>The unique identifier for the rule to exclude from the rule group.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ExcludedRule) -> dict:
    out: dict = {}
    out["RuleId"] = value["rule_id"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> ExcludedRule:
    out: ExcludedRule = {}  # type: ignore[typeddict-item]
    if data.get("RuleId") is not None:
        out["rule_id"] = data["RuleId"]
    else:
        out["rule_id"] = ""
    return out
