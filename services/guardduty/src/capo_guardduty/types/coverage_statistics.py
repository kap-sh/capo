"""Generated from Smithy shape ``com.amazonaws.guardduty#CoverageStatistics``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.count_by_coverage_status
    import capo_guardduty.types.count_by_resource_type


class CoverageStatistics(TypedDict, closed=True):
    count_by_resource_type: NotRequired[
        "capo_guardduty.types.count_by_resource_type.CountByResourceType"
    ]
    """<p>Represents coverage statistics for EKS clusters aggregated by resource type.</p>"""
    count_by_coverage_status: NotRequired[
        "capo_guardduty.types.count_by_coverage_status.CountByCoverageStatus"
    ]
    """<p>Represents coverage statistics for EKS clusters aggregated by coverage status.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CoverageStatistics:
    out: CoverageStatistics = {}  # type: ignore[typeddict-item]
    if data.get("countByResourceType") is not None:
        import capo_guardduty.types.count_by_resource_type

        out["count_by_resource_type"] = (
            capo_guardduty.types.count_by_resource_type._deserialize_json(
                data["countByResourceType"]
            )
        )
    if data.get("countByCoverageStatus") is not None:
        import capo_guardduty.types.count_by_coverage_status

        out["count_by_coverage_status"] = (
            capo_guardduty.types.count_by_coverage_status._deserialize_json(
                data["countByCoverageStatus"]
            )
        )
    return out
