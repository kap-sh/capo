"""Generated from Smithy shape ``com.amazonaws.emr#InstanceGroupTimeline``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.date


class InstanceGroupTimeline(TypedDict, closed=True):
    creation_date_time: NotRequired["capo_emr.types.date.Date"]
    """<p>The creation date and time of the instance group.</p>"""
    ready_date_time: NotRequired["capo_emr.types.date.Date"]
    """<p>The date and time when the instance group became ready to perform tasks.</p>"""
    end_date_time: NotRequired["capo_emr.types.date.Date"]
    """<p>The date and time when the instance group terminated.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> InstanceGroupTimeline:
    out: InstanceGroupTimeline = {}  # type: ignore[typeddict-item]
    if data.get("CreationDateTime") is not None:
        import capo_emr.types.date

        out["creation_date_time"] = capo_emr.types.date._deserialize_aws_json_1_1(
            data["CreationDateTime"]
        )
    if data.get("ReadyDateTime") is not None:
        import capo_emr.types.date

        out["ready_date_time"] = capo_emr.types.date._deserialize_aws_json_1_1(
            data["ReadyDateTime"]
        )
    if data.get("EndDateTime") is not None:
        import capo_emr.types.date

        out["end_date_time"] = capo_emr.types.date._deserialize_aws_json_1_1(
            data["EndDateTime"]
        )
    return out
