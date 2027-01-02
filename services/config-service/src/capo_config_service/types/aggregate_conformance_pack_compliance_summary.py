"""Generated from Smithy shape ``com.amazonaws.configservice#AggregateConformancePackComplianceSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.aggregate_conformance_pack_compliance_count
    import capo_config_service.types.string_with_char_limit256


class AggregateConformancePackComplianceSummary(TypedDict, closed=True):
    compliance_summary: NotRequired[
        "capo_config_service.types.aggregate_conformance_pack_compliance_count.AggregateConformancePackComplianceCount"
    ]
    """<p>Returns an <code>AggregateConformancePackComplianceCount</code> object. </p>"""
    group_name: NotRequired[
        "capo_config_service.types.string_with_char_limit256.StringWithCharLimit256"
    ]
    """<p>Groups the result based on Amazon Web Services account ID or Amazon Web Services Region.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AggregateConformancePackComplianceSummary:
    out: AggregateConformancePackComplianceSummary = {}  # type: ignore[typeddict-item]
    if data.get("ComplianceSummary") is not None:
        import capo_config_service.types.aggregate_conformance_pack_compliance_count

        out["compliance_summary"] = (
            capo_config_service.types.aggregate_conformance_pack_compliance_count._deserialize_aws_json_1_1(
                data["ComplianceSummary"]
            )
        )
    if data.get("GroupName") is not None:
        out["group_name"] = data["GroupName"]
    return out
