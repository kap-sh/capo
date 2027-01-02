"""Generated from Smithy shape ``com.amazonaws.configservice#ComplianceSummaryByResourceType``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.compliance_summary
    import capo_config_service.types.string_with_char_limit256


class ComplianceSummaryByResourceType(TypedDict, closed=True):
    resource_type: NotRequired[
        "capo_config_service.types.string_with_char_limit256.StringWithCharLimit256"
    ]
    """<p>The type of Amazon Web Services resource.</p>"""
    compliance_summary: NotRequired[
        "capo_config_service.types.compliance_summary.ComplianceSummary"
    ]
    """<p>The number of Amazon Web Services resources that are compliant or noncompliant, up to a maximum of 100 for each.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ComplianceSummaryByResourceType:
    out: ComplianceSummaryByResourceType = {}  # type: ignore[typeddict-item]
    if data.get("ResourceType") is not None:
        out["resource_type"] = data["ResourceType"]
    if data.get("ComplianceSummary") is not None:
        import capo_config_service.types.compliance_summary

        out["compliance_summary"] = (
            capo_config_service.types.compliance_summary._deserialize_aws_json_1_1(
                data["ComplianceSummary"]
            )
        )
    return out
