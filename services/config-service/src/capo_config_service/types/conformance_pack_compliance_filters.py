"""Generated from Smithy shape ``com.amazonaws.configservice#ConformancePackComplianceFilters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.conformance_pack_compliance_type
    import capo_config_service.types.conformance_pack_config_rule_names


class ConformancePackComplianceFilters(TypedDict, closed=True):
    config_rule_names: NotRequired[
        "capo_config_service.types.conformance_pack_config_rule_names.ConformancePackConfigRuleNames"
    ]
    """<p>Filters the results by Config rule names.</p>"""
    compliance_type: NotRequired[
        "capo_config_service.types.conformance_pack_compliance_type.ConformancePackComplianceType"
    ]
    """<p>Filters the results by compliance.</p> <p>The allowed values are <code>COMPLIANT</code> and <code>NON_COMPLIANT</code>. <code>INSUFFICIENT_DATA</code> is not supported.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ConformancePackComplianceFilters) -> dict:
    out: dict = {}
    if "config_rule_names" in value:
        import capo_config_service.types.conformance_pack_config_rule_names

        out["ConfigRuleNames"] = (
            capo_config_service.types.conformance_pack_config_rule_names._serialize_aws_json_1_1(
                value["config_rule_names"]
            )
        )
    if "compliance_type" in value:
        import capo_config_service.types.conformance_pack_compliance_type

        out["ComplianceType"] = (
            capo_config_service.types.conformance_pack_compliance_type._serialize_aws_json_1_1(
                value["compliance_type"]
            )
        )
    return out
