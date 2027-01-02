"""Generated from Smithy shape ``com.amazonaws.configservice#AggregateConformancePackCompliance``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.conformance_pack_compliance_type
    import capo_config_service.types.integer


class AggregateConformancePackCompliance(TypedDict, closed=True):
    compliance_type: NotRequired[
        "capo_config_service.types.conformance_pack_compliance_type.ConformancePackComplianceType"
    ]
    """<p>The compliance status of the conformance pack.</p>"""
    compliant_rule_count: "capo_config_service.types.integer.Integer"
    """<p>The number of compliant Config Rules.</p>"""
    non_compliant_rule_count: "capo_config_service.types.integer.Integer"
    """<p>The number of noncompliant Config Rules.</p>"""
    total_rule_count: "capo_config_service.types.integer.Integer"
    """<p>Total number of compliant rules, noncompliant rules, and the rules that do not have any applicable resources to evaluate upon resulting in insufficient data.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AggregateConformancePackCompliance:
    out: AggregateConformancePackCompliance = {}  # type: ignore[typeddict-item]
    if data.get("ComplianceType") is not None:
        import capo_config_service.types.conformance_pack_compliance_type

        out["compliance_type"] = (
            capo_config_service.types.conformance_pack_compliance_type._deserialize_aws_json_1_1(
                data["ComplianceType"]
            )
        )
    if data.get("CompliantRuleCount") is not None:
        out["compliant_rule_count"] = data["CompliantRuleCount"]
    else:
        out["compliant_rule_count"] = 0
    if data.get("NonCompliantRuleCount") is not None:
        out["non_compliant_rule_count"] = data["NonCompliantRuleCount"]
    else:
        out["non_compliant_rule_count"] = 0
    if data.get("TotalRuleCount") is not None:
        out["total_rule_count"] = data["TotalRuleCount"]
    else:
        out["total_rule_count"] = 0
    return out
