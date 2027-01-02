"""Generated from Smithy shape ``com.amazonaws.emr#StepTimeline``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.date


class StepTimeline(TypedDict, closed=True):
    creation_date_time: NotRequired["capo_emr.types.date.Date"]
    """<p>The date and time when the cluster step was created.</p>"""
    start_date_time: NotRequired["capo_emr.types.date.Date"]
    """<p>The date and time when the cluster step execution started.</p>"""
    end_date_time: NotRequired["capo_emr.types.date.Date"]
    """<p>The date and time when the cluster step execution completed or failed.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> StepTimeline:
    out: StepTimeline = {}  # type: ignore[typeddict-item]
    if data.get("CreationDateTime") is not None:
        import capo_emr.types.date

        out["creation_date_time"] = capo_emr.types.date._deserialize_aws_json_1_1(
            data["CreationDateTime"]
        )
    if data.get("StartDateTime") is not None:
        import capo_emr.types.date

        out["start_date_time"] = capo_emr.types.date._deserialize_aws_json_1_1(
            data["StartDateTime"]
        )
    if data.get("EndDateTime") is not None:
        import capo_emr.types.date

        out["end_date_time"] = capo_emr.types.date._deserialize_aws_json_1_1(
            data["EndDateTime"]
        )
    return out
