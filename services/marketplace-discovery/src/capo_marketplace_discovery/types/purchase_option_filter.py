"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#PurchaseOptionFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.purchase_option_filter_type
    import capo_marketplace_discovery.types.purchase_option_filter_value_list


class PurchaseOptionFilter(TypedDict, closed=True):
    filter_type: "capo_marketplace_discovery.types.purchase_option_filter_type.PurchaseOptionFilterType"
    """<p>The type of filter to apply. This field has one of the following values:</p> <dl> <dt>AVAILABILITY_STATUS</dt> <dd> <p>Filters by whether the purchase option is available or expired.</p> </dd> <dt>PRODUCT_ID</dt> <dd> <p>Filters by product.</p> </dd> <dt>PURCHASE_OPTION_TYPE</dt> <dd> <p>Filters by offer, offer set, or principal offer.</p> </dd> <dt>SELLER_OF_RECORD_PROFILE_ID</dt> <dd> <p>Filters by seller.</p> </dd> <dt>VISIBILITY_SCOPE</dt> <dd> <p>Filters by visibility.</p> </dd> </dl> <p>See <code>filterValues</code> for the values that each type accepts.</p>"""
    filter_values: "capo_marketplace_discovery.types.purchase_option_filter_value_list.PurchaseOptionFilterValueList"
    """<p>The values to filter by. Supported values depend on <code>filterType</code>:</p> <dl> <dt>AVAILABILITY_STATUS</dt> <dd> <p>One or more availability statuses to filter by: <code>AVAILABLE</code> or <code>EXPIRED</code>.</p> </dd> <dt>PRODUCT_ID</dt> <dd> <p>One or more product identifiers to filter by.</p> </dd> <dt>PURCHASE_OPTION_TYPE</dt> <dd> <p>One or more purchase option types to filter by: <code>OFFER</code>, <code>OFFERSET</code>, or <code>PRINCIPAL_OFFER</code>.</p> </dd> <dt>SELLER_OF_RECORD_PROFILE_ID</dt> <dd> <p>One or more seller profile identifiers to filter by.</p> </dd> <dt>VISIBILITY_SCOPE</dt> <dd> <p>The visibility scope to filter by: <code>PRIVATE</code>.</p> </dd> </dl> <p>To retrieve private offers and offer sets visible to you, use <code>VISIBILITY_SCOPE</code> with <code>PRIVATE</code>. Within one filter, a result matches if it has any of the values.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: PurchaseOptionFilter) -> dict:
    out: dict = {}
    import capo_marketplace_discovery.types.purchase_option_filter_type

    out["filterType"] = (
        capo_marketplace_discovery.types.purchase_option_filter_type.serialize_json(
            value["filter_type"]
        )
    )
    import capo_marketplace_discovery.types.purchase_option_filter_value_list

    out["filterValues"] = (
        capo_marketplace_discovery.types.purchase_option_filter_value_list.serialize_json(
            value["filter_values"]
        )
    )
    return out


def deserialize_json(data: dict) -> PurchaseOptionFilter:
    out: PurchaseOptionFilter = {}  # type: ignore[typeddict-item]
    if data.get("filterType") is not None:
        import capo_marketplace_discovery.types.purchase_option_filter_type

        out["filter_type"] = (
            capo_marketplace_discovery.types.purchase_option_filter_type.deserialize_json(
                data["filterType"]
            )
        )
    else:
        import typing

        out["filter_type"] = typing.cast(
            "capo_marketplace_discovery.types.purchase_option_filter_type.PurchaseOptionFilterType",
            "",
        )
    if data.get("filterValues") is not None:
        import capo_marketplace_discovery.types.purchase_option_filter_value_list

        out["filter_values"] = (
            capo_marketplace_discovery.types.purchase_option_filter_value_list.deserialize_json(
                data["filterValues"]
            )
        )
    else:
        out["filter_values"] = []
    return out
