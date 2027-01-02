"""Generated from Smithy shape ``com.amazonaws.fms#DnsRuleGroupLimitExceededViolation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fms.types.basic_integer
    import capo_fms.types.length_bounded_string
    import capo_fms.types.violation_target


class DnsRuleGroupLimitExceededViolation(TypedDict, closed=True):
    violation_target: NotRequired["capo_fms.types.violation_target.ViolationTarget"]
    """<p>Information about the VPC ID. </p>"""
    violation_target_description: NotRequired[
        "capo_fms.types.length_bounded_string.LengthBoundedString"
    ]
    """<p>A description of the violation that specifies the rule group and VPC.</p>"""
    number_of_rule_groups_already_associated: (
        "capo_fms.types.basic_integer.BasicInteger"
    )
    """<p>The number of rule groups currently associated with the VPC. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DnsRuleGroupLimitExceededViolation:
    out: DnsRuleGroupLimitExceededViolation = {}  # type: ignore[typeddict-item]
    if data.get("ViolationTarget") is not None:
        out["violation_target"] = data["ViolationTarget"]
    if data.get("ViolationTargetDescription") is not None:
        out["violation_target_description"] = data["ViolationTargetDescription"]
    if data.get("NumberOfRuleGroupsAlreadyAssociated") is not None:
        out["number_of_rule_groups_already_associated"] = data[
            "NumberOfRuleGroupsAlreadyAssociated"
        ]
    else:
        out["number_of_rule_groups_already_associated"] = 0
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DnsRuleGroupLimitExceededViolation:
    out: DnsRuleGroupLimitExceededViolation = {}  # type: ignore[typeddict-item]
    if data.get("ViolationTarget") is not None:
        out["violation_target"] = data["ViolationTarget"]
    if data.get("ViolationTargetDescription") is not None:
        out["violation_target_description"] = data["ViolationTargetDescription"]
    if data.get("NumberOfRuleGroupsAlreadyAssociated") is not None:
        out["number_of_rule_groups_already_associated"] = data[
            "NumberOfRuleGroupsAlreadyAssociated"
        ]
    else:
        out["number_of_rule_groups_already_associated"] = 0
    return out
