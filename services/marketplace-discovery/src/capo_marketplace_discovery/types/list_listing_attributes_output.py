"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#ListListingAttributesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.listing_attribute_results_list
    import capo_marketplace_discovery.types.locale
    import capo_marketplace_discovery.types.next_token


class ListListingAttributesOutput(TypedDict, closed=True):
    locale: NotRequired["capo_marketplace_discovery.types.locale.Locale"]
    """<p>The locale of the returned content. See <code>Locale</code> for details.</p>"""
    listing_attributes: "capo_marketplace_discovery.types.listing_attribute_results_list.ListingAttributeResultsList"
    """<p>The requested attributes. Each entry contains one attribute type.</p> <p>The order of attribute types in this list is not guaranteed.</p>"""
    next_token: NotRequired["capo_marketplace_discovery.types.next_token.NextToken"]
    """<p>If the service returns <code>nextToken</code>, more results are available. The value of <code>nextToken</code> is a unique pagination token for each page. Make the call again with the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. An expired pagination token returns a <code>ValidationException</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListListingAttributesOutput) -> dict:
    out: dict = {}
    if "locale" in value:
        out["locale"] = value["locale"]
    import capo_marketplace_discovery.types.listing_attribute_results_list

    out["listingAttributes"] = (
        capo_marketplace_discovery.types.listing_attribute_results_list.serialize_json(
            value["listing_attributes"]
        )
    )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListListingAttributesOutput:
    out: ListListingAttributesOutput = {}  # type: ignore[typeddict-item]
    if data.get("locale") is not None:
        out["locale"] = data["locale"]
    if data.get("listingAttributes") is not None:
        import capo_marketplace_discovery.types.listing_attribute_results_list

        out["listing_attributes"] = (
            capo_marketplace_discovery.types.listing_attribute_results_list.deserialize_json(
                data["listingAttributes"]
            )
        )
    else:
        out["listing_attributes"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
