"""Generated from Smithy shape ``com.amazonaws.frauddetector#GetRulesResult``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_frauddetector.types.rule_detail_list
    import capo_frauddetector.types.string


class GetRulesResult(TypedDict, closed=True):
    rule_details: NotRequired[
        "capo_frauddetector.types.rule_detail_list.RuleDetailList"
    ]
    """<p>The details of the requested rule.</p>"""
    next_token: NotRequired["capo_frauddetector.types.string.string"]
    """<p>The next page token to be used in subsequent requests.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetRulesResult:
    out: GetRulesResult = {}  # type: ignore[typeddict-item]
    if data.get("ruleDetails") is not None:
        import capo_frauddetector.types.rule_detail_list

        out["rule_details"] = (
            capo_frauddetector.types.rule_detail_list._deserialize_aws_json_1_1(
                data["ruleDetails"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


def _redact_sensitive(value: GetRulesResult) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "rule_details" in value:
        import capo_frauddetector.types.rule_detail_list

        out["rule_details"] = (
            capo_frauddetector.types.rule_detail_list._redact_sensitive(
                value["rule_details"]
            )
        )
    return out
