"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#DescribeElasticsearchInstanceTypeLimitsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.limits_by_role


class DescribeElasticsearchInstanceTypeLimitsResponse(TypedDict, closed=True):
    limits_by_role: NotRequired[
        "capo_elasticsearch_service.types.limits_by_role.LimitsByRole"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeElasticsearchInstanceTypeLimitsResponse:
    out: DescribeElasticsearchInstanceTypeLimitsResponse = {}  # type: ignore[typeddict-item]
    if data.get("LimitsByRole") is not None:
        import capo_elasticsearch_service.types.limits_by_role

        out["limits_by_role"] = (
            capo_elasticsearch_service.types.limits_by_role._deserialize_json(
                data["LimitsByRole"]
            )
        )
    return out
