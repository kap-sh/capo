"""Generated from Smithy shape ``com.amazonaws.outposts#CatalogItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.catalog_item_power_kva
    import capo_outposts.types.catalog_item_status
    import capo_outposts.types.catalog_item_weight_lbs
    import capo_outposts.types.ec2_capacity_list_definition
    import capo_outposts.types.rack_scaling_type
    import capo_outposts.types.sku_code
    import capo_outposts.types.supported_storage_list
    import capo_outposts.types.supported_uplink_gbps_list_definition


class CatalogItem(TypedDict, closed=True):
    catalog_item_id: NotRequired["capo_outposts.types.sku_code.SkuCode"]
    """<p> The ID of the catalog item. </p>"""
    item_status: NotRequired[
        "capo_outposts.types.catalog_item_status.CatalogItemStatus"
    ]
    """<p> The status of a catalog item. </p>"""
    ec2_capacities: NotRequired[
        "capo_outposts.types.ec2_capacity_list_definition.EC2CapacityListDefinition"
    ]
    """<p> Information about the EC2 capacity of an item. </p>"""
    power_kva: NotRequired[
        "capo_outposts.types.catalog_item_power_kva.CatalogItemPowerKva"
    ]
    """<p> Information about the power draw of an item. </p>"""
    weight_lbs: NotRequired[
        "capo_outposts.types.catalog_item_weight_lbs.CatalogItemWeightLbs"
    ]
    """<p> The weight of the item in pounds. </p>"""
    supported_uplink_gbps: NotRequired[
        "capo_outposts.types.supported_uplink_gbps_list_definition.SupportedUplinkGbpsListDefinition"
    ]
    """<p> The uplink speed this catalog item requires for the connection to the Region. </p>"""
    supported_storage: NotRequired[
        "capo_outposts.types.supported_storage_list.SupportedStorageList"
    ]
    """<p> The supported storage options for the catalog item. </p>"""
    rack_scaling_type: NotRequired[
        "capo_outposts.types.rack_scaling_type.RackScalingType"
    ]
    """<p>The rack scaling type supported by the catalog item. Valid values are <code>SINGLE_RACK</code> and <code>MULTI_RACK</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CatalogItem:
    out: CatalogItem = {}  # type: ignore[typeddict-item]
    if data.get("CatalogItemId") is not None:
        out["catalog_item_id"] = data["CatalogItemId"]
    if data.get("ItemStatus") is not None:
        import capo_outposts.types.catalog_item_status

        out["item_status"] = capo_outposts.types.catalog_item_status._deserialize_json(
            data["ItemStatus"]
        )
    if data.get("EC2Capacities") is not None:
        import capo_outposts.types.ec2_capacity_list_definition

        out["ec2_capacities"] = (
            capo_outposts.types.ec2_capacity_list_definition._deserialize_json(
                data["EC2Capacities"]
            )
        )
    if data.get("PowerKva") is not None:
        out["power_kva"] = float(data["PowerKva"])
    if data.get("WeightLbs") is not None:
        out["weight_lbs"] = data["WeightLbs"]
    if data.get("SupportedUplinkGbps") is not None:
        import capo_outposts.types.supported_uplink_gbps_list_definition

        out["supported_uplink_gbps"] = (
            capo_outposts.types.supported_uplink_gbps_list_definition._deserialize_json(
                data["SupportedUplinkGbps"]
            )
        )
    if data.get("SupportedStorage") is not None:
        import capo_outposts.types.supported_storage_list

        out["supported_storage"] = (
            capo_outposts.types.supported_storage_list._deserialize_json(
                data["SupportedStorage"]
            )
        )
    if data.get("RackScalingType") is not None:
        import capo_outposts.types.rack_scaling_type

        out["rack_scaling_type"] = (
            capo_outposts.types.rack_scaling_type._deserialize_json(
                data["RackScalingType"]
            )
        )
    return out
