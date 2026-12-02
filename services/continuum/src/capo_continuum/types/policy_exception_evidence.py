"""Generated from Smithy shape ``com.amazonaws.continuum#PolicyExceptionEvidence``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.policy_exception_arn
    import capo_continuum.types.policy_reference_arn
    import capo_continuum.types.rule_id_list


class PolicyExceptionEvidence(TypedDict, closed=True):
    exception_arn: "capo_continuum.types.policy_exception_arn.PolicyExceptionArn"
    """<p>The ARN of the policy exception.</p>"""
    policy_arn: "capo_continuum.types.policy_reference_arn.PolicyReferenceArn"
    """<p>The ARN of the policy that the exception applies to.</p>"""
    rule_ids: "capo_continuum.types.rule_id_list.RuleIdList"
    """<p>The IDs of the rules that the exception suppressed.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: PolicyExceptionEvidence) -> dict:
    out: dict = {}
    out["exceptionArn"] = value["exception_arn"]
    out["policyArn"] = value["policy_arn"]
    import capo_continuum.types.rule_id_list

    out["ruleIds"] = capo_continuum.types.rule_id_list.serialize_json(value["rule_ids"])
    return out


def deserialize_json(data: dict) -> PolicyExceptionEvidence:
    out: PolicyExceptionEvidence = {}  # type: ignore[typeddict-item]
    if data.get("exceptionArn") is not None:
        out["exception_arn"] = data["exceptionArn"]
    else:
        out["exception_arn"] = ""
    if data.get("policyArn") is not None:
        out["policy_arn"] = data["policyArn"]
    else:
        out["policy_arn"] = ""
    if data.get("ruleIds") is not None:
        import capo_continuum.types.rule_id_list

        out["rule_ids"] = capo_continuum.types.rule_id_list.deserialize_json(
            data["ruleIds"]
        )
    else:
        out["rule_ids"] = []
    return out
