"""Generated from Smithy shape ``com.amazonaws.glue#StatisticAnnotation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.hash_string
    import capo_glue.types.timestamp
    import capo_glue.types.timestamped_inclusion_annotation


class StatisticAnnotation(TypedDict, closed=True):
    profile_id: NotRequired["capo_glue.types.hash_string.HashString"]
    """<p>The Profile ID.</p>"""
    statistic_id: NotRequired["capo_glue.types.hash_string.HashString"]
    """<p>The Statistic ID.</p>"""
    statistic_recorded_on: NotRequired["capo_glue.types.timestamp.Timestamp"]
    """<p>The timestamp when the annotated statistic was recorded.</p>"""
    inclusion_annotation: NotRequired[
        "capo_glue.types.timestamped_inclusion_annotation.TimestampedInclusionAnnotation"
    ]
    """<p>The inclusion annotation applied to the statistic.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> StatisticAnnotation:
    out: StatisticAnnotation = {}  # type: ignore[typeddict-item]
    if data.get("ProfileId") is not None:
        out["profile_id"] = data["ProfileId"]
    if data.get("StatisticId") is not None:
        out["statistic_id"] = data["StatisticId"]
    if data.get("StatisticRecordedOn") is not None:
        import capo_glue.types.timestamp

        out["statistic_recorded_on"] = (
            capo_glue.types.timestamp._deserialize_aws_json_1_1(
                data["StatisticRecordedOn"]
            )
        )
    if data.get("InclusionAnnotation") is not None:
        import capo_glue.types.timestamped_inclusion_annotation

        out["inclusion_annotation"] = (
            capo_glue.types.timestamped_inclusion_annotation._deserialize_aws_json_1_1(
                data["InclusionAnnotation"]
            )
        )
    return out
