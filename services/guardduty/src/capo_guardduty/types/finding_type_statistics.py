"""Generated from Smithy shape ``com.amazonaws.guardduty#FindingTypeStatistics``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.integer
    import capo_guardduty.types.string
    import capo_guardduty.types.timestamp


class FindingTypeStatistics(TypedDict, closed=True):
    finding_type: NotRequired["capo_guardduty.types.string.String"]
    """<p>Name of the finding type.</p>"""
    last_generated_at: NotRequired["capo_guardduty.types.timestamp.Timestamp"]
    """<p>The timestamp at which this finding type was last generated in your environment.</p>"""
    total_findings: NotRequired["capo_guardduty.types.integer.Integer"]
    """<p>The total number of findings associated with generated for each distinct finding type.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FindingTypeStatistics:
    out: FindingTypeStatistics = {}  # type: ignore[typeddict-item]
    if data.get("findingType") is not None:
        out["finding_type"] = data["findingType"]
    if data.get("lastGeneratedAt") is not None:
        import capo_guardduty.types.timestamp

        out["last_generated_at"] = capo_guardduty.types.timestamp._deserialize_json(
            data["lastGeneratedAt"]
        )
    if data.get("totalFindings") is not None:
        out["total_findings"] = data["totalFindings"]
    return out
