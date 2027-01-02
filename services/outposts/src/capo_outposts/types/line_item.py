"""Generated from Smithy shape ``com.amazonaws.outposts#LineItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.line_item_asset_information_list
    import capo_outposts.types.line_item_id
    import capo_outposts.types.line_item_quantity
    import capo_outposts.types.line_item_status
    import capo_outposts.types.order_id
    import capo_outposts.types.shipment_information
    import capo_outposts.types.sku_code


class LineItem(TypedDict, closed=True):
    catalog_item_id: NotRequired["capo_outposts.types.sku_code.SkuCode"]
    """<p> The ID of the catalog item.</p>"""
    line_item_id: NotRequired["capo_outposts.types.line_item_id.LineItemId"]
    """<p>The ID of the line item.</p>"""
    quantity: NotRequired["capo_outposts.types.line_item_quantity.LineItemQuantity"]
    """<p>The quantity of the line item.</p>"""
    status: NotRequired["capo_outposts.types.line_item_status.LineItemStatus"]
    """<p>The status of the line item.</p>"""
    shipment_information: NotRequired[
        "capo_outposts.types.shipment_information.ShipmentInformation"
    ]
    """<p> Information about a line item shipment. </p>"""
    asset_information_list: NotRequired[
        "capo_outposts.types.line_item_asset_information_list.LineItemAssetInformationList"
    ]
    """<p> Information about assets. </p>"""
    previous_line_item_id: NotRequired["capo_outposts.types.line_item_id.LineItemId"]
    """<p>The ID of the previous line item.</p>"""
    previous_order_id: NotRequired["capo_outposts.types.order_id.OrderId"]
    """<p>The ID of the previous order.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LineItem:
    out: LineItem = {}  # type: ignore[typeddict-item]
    if data.get("CatalogItemId") is not None:
        out["catalog_item_id"] = data["CatalogItemId"]
    if data.get("LineItemId") is not None:
        out["line_item_id"] = data["LineItemId"]
    if data.get("Quantity") is not None:
        out["quantity"] = data["Quantity"]
    if data.get("Status") is not None:
        import capo_outposts.types.line_item_status

        out["status"] = capo_outposts.types.line_item_status._deserialize_json(
            data["Status"]
        )
    if data.get("ShipmentInformation") is not None:
        import capo_outposts.types.shipment_information

        out["shipment_information"] = (
            capo_outposts.types.shipment_information._deserialize_json(
                data["ShipmentInformation"]
            )
        )
    if data.get("AssetInformationList") is not None:
        import capo_outposts.types.line_item_asset_information_list

        out["asset_information_list"] = (
            capo_outposts.types.line_item_asset_information_list._deserialize_json(
                data["AssetInformationList"]
            )
        )
    if data.get("PreviousLineItemId") is not None:
        out["previous_line_item_id"] = data["PreviousLineItemId"]
    if data.get("PreviousOrderId") is not None:
        out["previous_order_id"] = data["PreviousOrderId"]
    return out
