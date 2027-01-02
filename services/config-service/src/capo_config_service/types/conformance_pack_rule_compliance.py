"""Generated from Smithy shape ``com.amazonaws.configservice#ConformancePackRuleCompliance``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.config_rule_name
    import capo_config_service.types.conformance_pack_compliance_type
    import capo_config_service.types.controls_list


class ConformancePackRuleCompliance(TypedDict, closed=True):
    config_rule_name: NotRequired[
        "capo_config_service.types.config_rule_name.ConfigRuleName"
    ]
    """<p>Name of the Config rule.</p>"""
    compliance_type: NotRequired[
        "capo_config_service.types.conformance_pack_compliance_type.ConformancePackComplianceType"
    ]
    """<p>Compliance of the Config rule.</p>"""
    controls: NotRequired["capo_config_service.types.controls_list.ControlsList"]
    """<p>Controls for the conformance pack. A control is a process to prevent or detect problems while meeting objectives. A control can align with a specific compliance regime or map to internal controls defined by an organization.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ConformancePackRuleCompliance:
    out: ConformancePackRuleCompliance = {}  # type: ignore[typeddict-item]
    if data.get("ConfigRuleName") is not None:
        out["config_rule_name"] = data["ConfigRuleName"]
    if data.get("ComplianceType") is not None:
        import capo_config_service.types.conformance_pack_compliance_type

        out["compliance_type"] = (
            capo_config_service.types.conformance_pack_compliance_type._deserialize_aws_json_1_1(
                data["ComplianceType"]
            )
        )
    if data.get("Controls") is not None:
        import capo_config_service.types.controls_list

        out["controls"] = (
            capo_config_service.types.controls_list._deserialize_aws_json_1_1(
                data["Controls"]
            )
        )
    return out
