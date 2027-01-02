"""Generated from Smithy shape ``com.amazonaws.securityhub#WafExcludedRule``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class WafExcludedRule(TypedDict, closed=True):
    rule_id: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The unique identifier for the rule to exclude from the rule group.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: WafExcludedRule) -> dict:
    out: dict = {}
    if "rule_id" in value:
        out["RuleId"] = value["rule_id"]
    return out


def _deserialize_json(data: dict) -> WafExcludedRule:
    out: WafExcludedRule = {}  # type: ignore[typeddict-item]
    if data.get("RuleId") is not None:
        out["rule_id"] = data["RuleId"]
    return out
