"""Generated from Smithy shape ``com.amazonaws.workmail#ImpersonationMatchedRule``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workmail.types.impersonation_rule_id
    import capo_workmail.types.impersonation_rule_name


class ImpersonationMatchedRule(TypedDict, closed=True):
    impersonation_rule_id: NotRequired[
        "capo_workmail.types.impersonation_rule_id.ImpersonationRuleId"
    ]
    """<p>The ID of the rule that matched the input</p>"""
    name: NotRequired[
        "capo_workmail.types.impersonation_rule_name.ImpersonationRuleName"
    ]
    """<p>The name of the rule that matched the input.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ImpersonationMatchedRule:
    out: ImpersonationMatchedRule = {}  # type: ignore[typeddict-item]
    if data.get("ImpersonationRuleId") is not None:
        out["impersonation_rule_id"] = data["ImpersonationRuleId"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    return out
