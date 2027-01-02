"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#DescribeReservedElasticsearchInstancesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.reserved_elasticsearch_instance_list
    import capo_elasticsearch_service.types.string


class DescribeReservedElasticsearchInstancesResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_elasticsearch_service.types.string.String"]
    """<p>Provides an identifier to allow retrieval of paginated results.</p>"""
    reserved_elasticsearch_instances: NotRequired[
        "capo_elasticsearch_service.types.reserved_elasticsearch_instance_list.ReservedElasticsearchInstanceList"
    ]
    """<p>List of reserved Elasticsearch instances.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeReservedElasticsearchInstancesResponse:
    out: DescribeReservedElasticsearchInstancesResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("ReservedElasticsearchInstances") is not None:
        import capo_elasticsearch_service.types.reserved_elasticsearch_instance_list

        out["reserved_elasticsearch_instances"] = (
            capo_elasticsearch_service.types.reserved_elasticsearch_instance_list._deserialize_json(
                data["ReservedElasticsearchInstances"]
            )
        )
    return out
