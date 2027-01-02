"""Generated from Smithy shape ``com.amazonaws.emr#InstanceFleetTimeline``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.date


class InstanceFleetTimeline(TypedDict, closed=True):
    creation_date_time: NotRequired["capo_emr.types.date.Date"]
    """<p>The time and date the instance fleet was created.</p>"""
    ready_date_time: NotRequired["capo_emr.types.date.Date"]
    """<p>The time and date the instance fleet was ready to run jobs.</p>"""
    end_date_time: NotRequired["capo_emr.types.date.Date"]
    """<p>The time and date the instance fleet terminated.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> InstanceFleetTimeline:
    out: InstanceFleetTimeline = {}  # type: ignore[typeddict-item]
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
