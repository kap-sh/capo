"""Generated from Smithy shape ``com.amazonaws.continuum#PolicyRuleMatchEvidence``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.enforcement_mode
    import capo_continuum.types.policy_arn
    import capo_continuum.types.rule_id


class PolicyRuleMatchEvidence(TypedDict, closed=True):
    policy_arn: "capo_continuum.types.policy_arn.PolicyArn"
    """<p>The ARN of the policy.</p>"""
    rule_id: "capo_continuum.types.rule_id.RuleId"
    """<p>The ID of the rule that matched.</p>"""
    enforcement_mode: "capo_continuum.types.enforcement_mode.EnforcementMode"
    """<p>The enforcement mode of the rule.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: PolicyRuleMatchEvidence) -> dict:
    out: dict = {}
    out["policyArn"] = value["policy_arn"]
    out["ruleId"] = value["rule_id"]
    import capo_continuum.types.enforcement_mode

    out["enforcementMode"] = capo_continuum.types.enforcement_mode.serialize_json(
        value["enforcement_mode"]
    )
    return out


def deserialize_json(data: dict) -> PolicyRuleMatchEvidence:
    out: PolicyRuleMatchEvidence = {}  # type: ignore[typeddict-item]
    if data.get("policyArn") is not None:
        out["policy_arn"] = data["policyArn"]
    else:
        out["policy_arn"] = ""
    if data.get("ruleId") is not None:
        out["rule_id"] = data["ruleId"]
    else:
        out["rule_id"] = ""
    if data.get("enforcementMode") is not None:
        import capo_continuum.types.enforcement_mode

        out["enforcement_mode"] = (
            capo_continuum.types.enforcement_mode.deserialize_json(
                data["enforcementMode"]
            )
        )
    else:
        import typing

        out["enforcement_mode"] = typing.cast(
            "capo_continuum.types.enforcement_mode.EnforcementMode", ""
        )
    return out
