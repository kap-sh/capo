"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#PurchaseReservedElasticsearchInstanceOfferingResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.guid
    import capo_elasticsearch_service.types.reservation_token


class PurchaseReservedElasticsearchInstanceOfferingResponse(TypedDict, closed=True):
    reserved_elasticsearch_instance_id: NotRequired[
        "capo_elasticsearch_service.types.guid.GUID"
    ]
    """<p>Details of the reserved Elasticsearch instance which was purchased.</p>"""
    reservation_name: NotRequired[
        "capo_elasticsearch_service.types.reservation_token.ReservationToken"
    ]
    """<p>The customer-specified identifier used to track this reservation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(
    data: dict,
) -> PurchaseReservedElasticsearchInstanceOfferingResponse:
    out: PurchaseReservedElasticsearchInstanceOfferingResponse = {}  # type: ignore[typeddict-item]
    if data.get("ReservedElasticsearchInstanceId") is not None:
        out["reserved_elasticsearch_instance_id"] = data[
            "ReservedElasticsearchInstanceId"
        ]
    if data.get("ReservationName") is not None:
        out["reservation_name"] = data["ReservationName"]
    return out
