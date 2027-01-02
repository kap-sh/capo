"""Generated from Smithy shape ``com.amazonaws.continuum#DecisionEvidence``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_continuum.errors import DeserializationError
from capo_continuum.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_continuum.types.mandatory_baseline_evidence
    import capo_continuum.types.policy_exception_evidence
    import capo_continuum.types.policy_rule_match_evidence


class DecisionEvidenceMandatoryBaselineMember(TypedDict, closed=True):
    mandatoryBaseline: (
        "capo_continuum.types.mandatory_baseline_evidence.MandatoryBaselineEvidence"
    )


class DecisionEvidencePolicyRuleMatchMember(TypedDict, closed=True):
    policyRuleMatch: (
        "capo_continuum.types.policy_rule_match_evidence.PolicyRuleMatchEvidence"
    )


class DecisionEvidencePolicyExceptionMember(TypedDict, closed=True):
    policyException: (
        "capo_continuum.types.policy_exception_evidence.PolicyExceptionEvidence"
    )


DecisionEvidence: TypeAlias = (
    DecisionEvidenceMandatoryBaselineMember
    | DecisionEvidencePolicyRuleMatchMember
    | DecisionEvidencePolicyExceptionMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DecisionEvidence:
    if data.get("mandatoryBaseline") is not None:
        import capo_continuum.types.mandatory_baseline_evidence

        return {
            "mandatoryBaseline": capo_continuum.types.mandatory_baseline_evidence._deserialize_json(
                data["mandatoryBaseline"]
            )
        }
    elif data.get("policyRuleMatch") is not None:
        import capo_continuum.types.policy_rule_match_evidence

        return {
            "policyRuleMatch": capo_continuum.types.policy_rule_match_evidence._deserialize_json(
                data["policyRuleMatch"]
            )
        }
    elif data.get("policyException") is not None:
        import capo_continuum.types.policy_exception_evidence

        return {
            "policyException": capo_continuum.types.policy_exception_evidence._deserialize_json(
                data["policyException"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("DecisionEvidence: no recognized variant key")
