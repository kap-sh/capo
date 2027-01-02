"""Generated from Smithy shape ``com.amazonaws.devicefarm#ListOfferingPromotionsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_device_farm.types.offering_promotions
    import capo_device_farm.types.pagination_token


class ListOfferingPromotionsResult(TypedDict, closed=True):
    offering_promotions: NotRequired[
        "capo_device_farm.types.offering_promotions.OfferingPromotions"
    ]
    """<p>Information about the offering promotions.</p>"""
    next_token: NotRequired["capo_device_farm.types.pagination_token.PaginationToken"]
    """<p>An identifier to be used in the next call to this operation, to return the next set of items in the list.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListOfferingPromotionsResult:
    out: ListOfferingPromotionsResult = {}  # type: ignore[typeddict-item]
    if data.get("offeringPromotions") is not None:
        import capo_device_farm.types.offering_promotions

        out["offering_promotions"] = (
            capo_device_farm.types.offering_promotions._deserialize_aws_json_1_1(
                data["offeringPromotions"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
