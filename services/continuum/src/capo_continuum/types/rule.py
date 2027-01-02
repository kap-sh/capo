"""Generated from Smithy shape ``com.amazonaws.continuum#Rule``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_continuum.errors import DeserializationError

if TYPE_CHECKING:
    import capo_continuum.types.deny_when
    import capo_continuum.types.policy_enforcement_mode
    import capo_continuum.types.rule_id


class Rule(TypedDict, closed=True):
    rule_id: "capo_continuum.types.rule_id.RuleId"
    """<p>The identifier of the rule, unique within the policy. Policy exceptions and decision evidence refer to rules by this ID.</p>"""
    enforcement_mode: (
        "capo_continuum.types.policy_enforcement_mode.PolicyEnforcementMode"
    )
    """<p>What happens when the rule matches. ENFORCE denies the package. AUDIT records the match and allows the package.</p>"""
    deny_when: "capo_continuum.types.deny_when.DenyWhen"
    """<p>The conditions that must all be true for the rule to match.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Rule) -> dict:
    out: dict = {}
    out["ruleId"] = value["rule_id"]
    import capo_continuum.types.policy_enforcement_mode

    out["enforcementMode"] = (
        capo_continuum.types.policy_enforcement_mode._serialize_json(
            value["enforcement_mode"]
        )
    )
    import capo_continuum.types.deny_when

    out["denyWhen"] = capo_continuum.types.deny_when._serialize_json(value["deny_when"])
    return out


def _deserialize_json(data: dict) -> Rule:
    out: Rule = {}  # type: ignore[typeddict-item]
    if data.get("ruleId") is not None:
        out["rule_id"] = data["ruleId"]
    else:
        out["rule_id"] = ""
    if data.get("enforcementMode") is not None:
        import capo_continuum.types.policy_enforcement_mode

        out["enforcement_mode"] = (
            capo_continuum.types.policy_enforcement_mode._deserialize_json(
                data["enforcementMode"]
            )
        )
    else:
        import typing

        out["enforcement_mode"] = typing.cast(
            "capo_continuum.types.policy_enforcement_mode.PolicyEnforcementMode", ""
        )
    if data.get("denyWhen") is not None:
        import capo_continuum.types.deny_when

        out["deny_when"] = capo_continuum.types.deny_when._deserialize_json(
            data["denyWhen"]
        )
    else:
        raise DeserializationError("Rule.deny_when required")
    return out
