"""Generated from Smithy shape ``com.amazonaws.outposts#Outpost``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.availability_zone
    import capo_outposts.types.availability_zone_id
    import capo_outposts.types.life_cycle_status
    import capo_outposts.types.outpost_arn
    import capo_outposts.types.outpost_description
    import capo_outposts.types.outpost_generation
    import capo_outposts.types.outpost_id
    import capo_outposts.types.outpost_name
    import capo_outposts.types.owner_id
    import capo_outposts.types.rack_scaling_type
    import capo_outposts.types.site_arn
    import capo_outposts.types.site_id
    import capo_outposts.types.supported_hardware_type
    import capo_outposts.types.tag_map


class Outpost(TypedDict, closed=True):
    outpost_id: NotRequired["capo_outposts.types.outpost_id.OutpostId"]
    """<p> The ID of the Outpost. </p>"""
    owner_id: NotRequired["capo_outposts.types.owner_id.OwnerId"]
    outpost_arn: NotRequired["capo_outposts.types.outpost_arn.OutpostArn"]
    site_id: NotRequired["capo_outposts.types.site_id.SiteId"]
    name: NotRequired["capo_outposts.types.outpost_name.OutpostName"]
    description: NotRequired[
        "capo_outposts.types.outpost_description.OutpostDescription"
    ]
    life_cycle_status: NotRequired[
        "capo_outposts.types.life_cycle_status.LifeCycleStatus"
    ]
    availability_zone: NotRequired[
        "capo_outposts.types.availability_zone.AvailabilityZone"
    ]
    availability_zone_id: NotRequired[
        "capo_outposts.types.availability_zone_id.AvailabilityZoneId"
    ]
    tags: NotRequired["capo_outposts.types.tag_map.TagMap"]
    """<p>The Outpost tags.</p>"""
    site_arn: NotRequired["capo_outposts.types.site_arn.SiteArn"]
    supported_hardware_type: NotRequired[
        "capo_outposts.types.supported_hardware_type.SupportedHardwareType"
    ]
    """<p> The hardware type. </p>"""
    generation: NotRequired["capo_outposts.types.outpost_generation.OutpostGeneration"]
    """<p>The Outpost generation. Valid values are <code>GENERATION_1</code> for first-generation rack deployments and <code>GENERATION_2</code> for second-generation rack deployments.</p>"""
    rack_scaling_type: NotRequired[
        "capo_outposts.types.rack_scaling_type.RackScalingType"
    ]
    """<p>The rack scaling type. Valid values are <code>SINGLE_RACK</code> for single-rack Outposts and <code>MULTI_RACK</code> for multi-rack Outposts that can expand across multiple racks.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Outpost:
    out: Outpost = {}  # type: ignore[typeddict-item]
    if data.get("OutpostId") is not None:
        out["outpost_id"] = data["OutpostId"]
    if data.get("OwnerId") is not None:
        out["owner_id"] = data["OwnerId"]
    if data.get("OutpostArn") is not None:
        out["outpost_arn"] = data["OutpostArn"]
    if data.get("SiteId") is not None:
        out["site_id"] = data["SiteId"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("LifeCycleStatus") is not None:
        out["life_cycle_status"] = data["LifeCycleStatus"]
    if data.get("AvailabilityZone") is not None:
        out["availability_zone"] = data["AvailabilityZone"]
    if data.get("AvailabilityZoneId") is not None:
        out["availability_zone_id"] = data["AvailabilityZoneId"]
    if data.get("Tags") is not None:
        import capo_outposts.types.tag_map

        out["tags"] = capo_outposts.types.tag_map._deserialize_json(data["Tags"])
    if data.get("SiteArn") is not None:
        out["site_arn"] = data["SiteArn"]
    if data.get("SupportedHardwareType") is not None:
        import capo_outposts.types.supported_hardware_type

        out["supported_hardware_type"] = (
            capo_outposts.types.supported_hardware_type._deserialize_json(
                data["SupportedHardwareType"]
            )
        )
    if data.get("Generation") is not None:
        import capo_outposts.types.outpost_generation

        out["generation"] = capo_outposts.types.outpost_generation._deserialize_json(
            data["Generation"]
        )
    if data.get("RackScalingType") is not None:
        import capo_outposts.types.rack_scaling_type

        out["rack_scaling_type"] = (
            capo_outposts.types.rack_scaling_type._deserialize_json(
                data["RackScalingType"]
            )
        )
    return out
