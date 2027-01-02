"""Generated from Smithy shape ``com.amazonaws.securityhub#ResourceFindingsSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.integer
    import capo_securityhub.types.non_empty_string
    import capo_securityhub.types.resource_severity_breakdown


class ResourceFindingsSummary(TypedDict, closed=True):
    finding_type: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The category or classification of the security finding.</p>"""
    product_name: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The name of the product associated with the security finding.</p>"""
    total_findings: NotRequired["capo_securityhub.types.integer.Integer"]
    """<p>The total count of security findings.</p>"""
    severities: NotRequired[
        "capo_securityhub.types.resource_severity_breakdown.ResourceSeverityBreakdown"
    ]
    """<p>A breakdown of security findings by their severity levels.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ResourceFindingsSummary:
    out: ResourceFindingsSummary = {}  # type: ignore[typeddict-item]
    if data.get("FindingType") is not None:
        out["finding_type"] = data["FindingType"]
    if data.get("ProductName") is not None:
        out["product_name"] = data["ProductName"]
    if data.get("TotalFindings") is not None:
        out["total_findings"] = data["TotalFindings"]
    if data.get("Severities") is not None:
        import capo_securityhub.types.resource_severity_breakdown

        out["severities"] = (
            capo_securityhub.types.resource_severity_breakdown._deserialize_json(
                data["Severities"]
            )
        )
    return out
