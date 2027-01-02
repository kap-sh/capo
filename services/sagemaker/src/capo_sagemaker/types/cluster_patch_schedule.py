"""Generated from Smithy shape ``com.amazonaws.sagemaker#ClusterPatchSchedule``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.timestamp


class ClusterPatchSchedule(TypedDict, closed=True):
    next_patch_date: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The date and time of the next scheduled automatic patch. The system sets this automatically when a patch is detected. Use this field to reschedule the patch to a different date.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ClusterPatchSchedule) -> dict:
    out: dict = {}
    if "next_patch_date" in value:
        import capo_sagemaker.types.timestamp

        out["NextPatchDate"] = capo_sagemaker.types.timestamp._serialize_aws_json_1_1(
            value["next_patch_date"]
        )
    return out
