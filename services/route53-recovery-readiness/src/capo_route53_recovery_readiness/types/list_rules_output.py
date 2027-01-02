"""Generated from Smithy shape ``com.amazonaws.route53recoveryreadiness#ListRulesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_route53_recovery_readiness.types.__string_max64
    import capo_route53_recovery_readiness.types.__string_max256


class ListRulesOutput(TypedDict, closed=True):
    resource_type: NotRequired[
        "capo_route53_recovery_readiness.types.__string_max64.__stringMax64"
    ]
    """<p>The resource type that the readiness rule applies to.</p>"""
    rule_description: NotRequired[
        "capo_route53_recovery_readiness.types.__string_max256.__stringMax256"
    ]
    """<p>The description of a readiness rule.</p>"""
    rule_id: NotRequired[
        "capo_route53_recovery_readiness.types.__string_max64.__stringMax64"
    ]
    """<p>The ID for the readiness rule.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListRulesOutput:
    out: ListRulesOutput = {}  # type: ignore[typeddict-item]
    if data.get("resourceType") is not None:
        out["resource_type"] = data["resourceType"]
    if data.get("ruleDescription") is not None:
        out["rule_description"] = data["ruleDescription"]
    if data.get("ruleId") is not None:
        out["rule_id"] = data["ruleId"]
    return out
