"""Generated from Smithy shape ``com.amazonaws.configservice#ComplianceSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.compliance_contributor_count
    import capo_config_service.types.date


class ComplianceSummary(TypedDict, closed=True):
    compliant_resource_count: NotRequired[
        "capo_config_service.types.compliance_contributor_count.ComplianceContributorCount"
    ]
    """<p>The number of Config rules or Amazon Web Services resources that are compliant, up to a maximum of 25 for rules and 100 for resources.</p>"""
    non_compliant_resource_count: NotRequired[
        "capo_config_service.types.compliance_contributor_count.ComplianceContributorCount"
    ]
    """<p>The number of Config rules or Amazon Web Services resources that are noncompliant, up to a maximum of 25 for rules and 100 for resources.</p>"""
    compliance_summary_timestamp: NotRequired["capo_config_service.types.date.Date"]
    """<p>The time that Config created the compliance summary.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ComplianceSummary:
    out: ComplianceSummary = {}  # type: ignore[typeddict-item]
    if data.get("CompliantResourceCount") is not None:
        import capo_config_service.types.compliance_contributor_count

        out["compliant_resource_count"] = (
            capo_config_service.types.compliance_contributor_count._deserialize_aws_json_1_1(
                data["CompliantResourceCount"]
            )
        )
    if data.get("NonCompliantResourceCount") is not None:
        import capo_config_service.types.compliance_contributor_count

        out["non_compliant_resource_count"] = (
            capo_config_service.types.compliance_contributor_count._deserialize_aws_json_1_1(
                data["NonCompliantResourceCount"]
            )
        )
    if data.get("ComplianceSummaryTimestamp") is not None:
        import capo_config_service.types.date

        out["compliance_summary_timestamp"] = (
            capo_config_service.types.date._deserialize_aws_json_1_1(
                data["ComplianceSummaryTimestamp"]
            )
        )
    return out
