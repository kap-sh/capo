"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#DescribeReservedElasticsearchInstanceOfferingsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.next_token
    import capo_elasticsearch_service.types.reserved_elasticsearch_instance_offering_list


class DescribeReservedElasticsearchInstanceOfferingsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_elasticsearch_service.types.next_token.NextToken"]
    """<p>Provides an identifier to allow retrieval of paginated results.</p>"""
    reserved_elasticsearch_instance_offerings: NotRequired[
        "capo_elasticsearch_service.types.reserved_elasticsearch_instance_offering_list.ReservedElasticsearchInstanceOfferingList"
    ]
    """<p>List of reserved Elasticsearch instance offerings</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(
    data: dict,
) -> DescribeReservedElasticsearchInstanceOfferingsResponse:
    out: DescribeReservedElasticsearchInstanceOfferingsResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("ReservedElasticsearchInstanceOfferings") is not None:
        import capo_elasticsearch_service.types.reserved_elasticsearch_instance_offering_list

        out["reserved_elasticsearch_instance_offerings"] = (
            capo_elasticsearch_service.types.reserved_elasticsearch_instance_offering_list._deserialize_json(
                data["ReservedElasticsearchInstanceOfferings"]
            )
        )
    return out
