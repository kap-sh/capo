"""Generated from Smithy shape ``com.amazonaws.macie2#GetResourceProfileResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__boolean
    import capo_macie2.types.__integer
    import capo_macie2.types.__timestamp_iso8601
    import capo_macie2.types.resource_statistics


class GetResourceProfileResponse(TypedDict, closed=True):
    profile_updated_at: NotRequired[
        "capo_macie2.types.__timestamp_iso8601.__timestampIso8601"
    ]
    """<p>The date and time, in UTC and extended ISO 8601 format, when Amazon Macie most recently recalculated sensitive data discovery statistics and details for the bucket. If the bucket's sensitivity score is calculated automatically, this includes the score.</p>"""
    sensitivity_score: NotRequired["capo_macie2.types.__integer.__integer"]
    """<p>The current sensitivity score for the bucket, ranging from -1 (classification error) to 100 (sensitive). By default, this score is calculated automatically based on the amount of data that Amazon Macie has analyzed in the bucket and the amount of sensitive data that Macie has found in the bucket.</p>"""
    sensitivity_score_overridden: NotRequired["capo_macie2.types.__boolean.__boolean"]
    """<p>Specifies whether the bucket's current sensitivity score was set manually. If this value is true, the score was manually changed to 100. If this value is false, the score was calculated automatically by Amazon Macie.</p>"""
    statistics: NotRequired["capo_macie2.types.resource_statistics.ResourceStatistics"]
    """<p>The sensitive data discovery statistics for the bucket. The statistics capture the results of automated sensitive data discovery activities that Amazon Macie has performed for the bucket.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetResourceProfileResponse:
    out: GetResourceProfileResponse = {}  # type: ignore[typeddict-item]
    if data.get("profileUpdatedAt") is not None:
        import capo_macie2.types.__timestamp_iso8601

        out["profile_updated_at"] = (
            capo_macie2.types.__timestamp_iso8601._deserialize_json(
                data["profileUpdatedAt"]
            )
        )
    if data.get("sensitivityScore") is not None:
        out["sensitivity_score"] = data["sensitivityScore"]
    if data.get("sensitivityScoreOverridden") is not None:
        out["sensitivity_score_overridden"] = data["sensitivityScoreOverridden"]
    if data.get("statistics") is not None:
        import capo_macie2.types.resource_statistics

        out["statistics"] = capo_macie2.types.resource_statistics._deserialize_json(
            data["statistics"]
        )
    return out
