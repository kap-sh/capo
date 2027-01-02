"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsWafRegionalWebAclRulesListOverrideActionDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class AwsWafRegionalWebAclRulesListOverrideActionDetails(TypedDict, closed=True):
    type: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>Overrides the rule evaluation result in the rule group. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsWafRegionalWebAclRulesListOverrideActionDetails) -> dict:
    out: dict = {}
    if "type" in value:
        out["Type"] = value["type"]
    return out


def _deserialize_json(data: dict) -> AwsWafRegionalWebAclRulesListOverrideActionDetails:
    out: AwsWafRegionalWebAclRulesListOverrideActionDetails = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        out["type"] = data["Type"]
    return out
