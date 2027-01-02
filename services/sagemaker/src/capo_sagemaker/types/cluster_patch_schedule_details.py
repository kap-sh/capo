"""Generated from Smithy shape ``com.amazonaws.sagemaker#ClusterPatchScheduleDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.timestamp


class ClusterPatchScheduleDetails(TypedDict, closed=True):
    next_patch_date: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The date and time of the next scheduled automatic patch.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ClusterPatchScheduleDetails:
    out: ClusterPatchScheduleDetails = {}  # type: ignore[typeddict-item]
    if data.get("NextPatchDate") is not None:
        import capo_sagemaker.types.timestamp

        out["next_patch_date"] = (
            capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
                data["NextPatchDate"]
            )
        )
    return out
