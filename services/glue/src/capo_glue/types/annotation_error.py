"""Generated from Smithy shape ``com.amazonaws.glue#AnnotationError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.description_string
    import capo_glue.types.hash_string


class AnnotationError(TypedDict, closed=True):
    profile_id: NotRequired["capo_glue.types.hash_string.HashString"]
    """<p>The Profile ID for the failed annotation.</p>"""
    statistic_id: NotRequired["capo_glue.types.hash_string.HashString"]
    """<p>The Statistic ID for the failed annotation.</p>"""
    failure_reason: NotRequired["capo_glue.types.description_string.DescriptionString"]
    """<p>The reason why the annotation failed.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AnnotationError:
    out: AnnotationError = {}  # type: ignore[typeddict-item]
    if data.get("ProfileId") is not None:
        out["profile_id"] = data["ProfileId"]
    if data.get("StatisticId") is not None:
        out["statistic_id"] = data["StatisticId"]
    if data.get("FailureReason") is not None:
        out["failure_reason"] = data["FailureReason"]
    return out
