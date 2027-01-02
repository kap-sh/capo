"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#InternalAccessFindingsStatistics``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_accessanalyzer.types.internal_access_resource_type_statistics_map


class InternalAccessFindingsStatistics(TypedDict, closed=True):
    resource_type_statistics: NotRequired[
        "capo_accessanalyzer.types.internal_access_resource_type_statistics_map.InternalAccessResourceTypeStatisticsMap"
    ]
    """<p>The total number of active findings for each resource type of the specified internal access analyzer.</p>"""
    total_active_findings: NotRequired["int"]
    """<p>The number of active findings for the specified internal access analyzer.</p>"""
    total_archived_findings: NotRequired["int"]
    """<p>The number of archived findings for the specified internal access analyzer.</p>"""
    total_resolved_findings: NotRequired["int"]
    """<p>The number of resolved findings for the specified internal access analyzer.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InternalAccessFindingsStatistics:
    out: InternalAccessFindingsStatistics = {}  # type: ignore[typeddict-item]
    if data.get("resourceTypeStatistics") is not None:
        import capo_accessanalyzer.types.internal_access_resource_type_statistics_map

        out["resource_type_statistics"] = (
            capo_accessanalyzer.types.internal_access_resource_type_statistics_map._deserialize_json(
                data["resourceTypeStatistics"]
            )
        )
    if data.get("totalActiveFindings") is not None:
        out["total_active_findings"] = data["totalActiveFindings"]
    if data.get("totalArchivedFindings") is not None:
        out["total_archived_findings"] = data["totalArchivedFindings"]
    if data.get("totalResolvedFindings") is not None:
        out["total_resolved_findings"] = data["totalResolvedFindings"]
    return out
