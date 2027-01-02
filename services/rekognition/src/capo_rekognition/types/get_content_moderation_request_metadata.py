"""Generated from Smithy shape ``com.amazonaws.rekognition#GetContentModerationRequestMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.content_moderation_aggregate_by
    import capo_rekognition.types.content_moderation_sort_by


class GetContentModerationRequestMetadata(TypedDict, closed=True):
    sort_by: NotRequired[
        "capo_rekognition.types.content_moderation_sort_by.ContentModerationSortBy"
    ]
    """<p>The sorting method chosen for a GetContentModeration request.</p>"""
    aggregate_by: NotRequired[
        "capo_rekognition.types.content_moderation_aggregate_by.ContentModerationAggregateBy"
    ]
    """<p>The aggregation method chosen for a GetContentModeration request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetContentModerationRequestMetadata:
    out: GetContentModerationRequestMetadata = {}  # type: ignore[typeddict-item]
    if data.get("SortBy") is not None:
        import capo_rekognition.types.content_moderation_sort_by

        out["sort_by"] = (
            capo_rekognition.types.content_moderation_sort_by._deserialize_aws_json_1_1(
                data["SortBy"]
            )
        )
    if data.get("AggregateBy") is not None:
        import capo_rekognition.types.content_moderation_aggregate_by

        out["aggregate_by"] = (
            capo_rekognition.types.content_moderation_aggregate_by._deserialize_aws_json_1_1(
                data["AggregateBy"]
            )
        )
    return out
