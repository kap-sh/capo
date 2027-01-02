"""Generated from Smithy shape ``com.amazonaws.wellarchitected#MilestoneSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_wellarchitected.types.milestone_name
    import capo_wellarchitected.types.milestone_number
    import capo_wellarchitected.types.workload_summary


class MilestoneSummary(TypedDict, closed=True):
    milestone_number: NotRequired[
        "capo_wellarchitected.types.milestone_number.MilestoneNumber"
    ]
    milestone_name: NotRequired[
        "capo_wellarchitected.types.milestone_name.MilestoneName"
    ]
    recorded_at: NotRequired["datetime.datetime"]
    """<p>The date and time when the milestone was recorded.</p>"""
    workload_summary: NotRequired[
        "capo_wellarchitected.types.workload_summary.WorkloadSummary"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> MilestoneSummary:
    out: MilestoneSummary = {}  # type: ignore[typeddict-item]
    if data.get("MilestoneNumber") is not None:
        out["milestone_number"] = data["MilestoneNumber"]
    if data.get("MilestoneName") is not None:
        out["milestone_name"] = data["MilestoneName"]
    if data.get("RecordedAt") is not None:
        import capo_wellarchitected.types._prelude.timestamp

        out["recorded_at"] = (
            capo_wellarchitected.types._prelude.timestamp._deserialize_json(
                data["RecordedAt"]
            )
        )
    if data.get("WorkloadSummary") is not None:
        import capo_wellarchitected.types.workload_summary

        out["workload_summary"] = (
            capo_wellarchitected.types.workload_summary._deserialize_json(
                data["WorkloadSummary"]
            )
        )
    return out
