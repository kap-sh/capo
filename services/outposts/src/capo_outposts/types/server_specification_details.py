"""Generated from Smithy shape ``com.amazonaws.outposts#ServerSpecificationDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.ec2_capacity_list_definition
    import capo_outposts.types.nullable_float
    import capo_outposts.types.rack_unit_height


class ServerSpecificationDetails(TypedDict, closed=True):
    server_power_draw_kva: NotRequired[
        "capo_outposts.types.nullable_float.NullableFloat"
    ]
    """<p>The maximum power draw of the server in kVA.</p>"""
    server_weight_lbs: NotRequired["capo_outposts.types.nullable_float.NullableFloat"]
    """<p>The weight of the server in pounds.</p>"""
    server_height_inches: NotRequired[
        "capo_outposts.types.nullable_float.NullableFloat"
    ]
    """<p>The height of the server in inches.</p>"""
    server_width_inches: NotRequired["capo_outposts.types.nullable_float.NullableFloat"]
    """<p>The width of the server in inches.</p>"""
    server_depth_inches: NotRequired["capo_outposts.types.nullable_float.NullableFloat"]
    """<p>The depth of the server in inches.</p>"""
    rack_unit_height: NotRequired["capo_outposts.types.rack_unit_height.RackUnitHeight"]
    """<p>The rack unit height of the server.</p> <ul> <li> <p> <code>HEIGHT_2U</code> - 2 rack units.</p> </li> <li> <p> <code>HEIGHT_1U</code> - 1 rack unit.</p> </li> </ul>"""
    ec2_capacities: NotRequired[
        "capo_outposts.types.ec2_capacity_list_definition.EC2CapacityListDefinition"
    ]
    """<p>The Amazon EC2 capacities for the server.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ServerSpecificationDetails:
    out: ServerSpecificationDetails = {}  # type: ignore[typeddict-item]
    if data.get("ServerPowerDrawKva") is not None:
        out["server_power_draw_kva"] = float(data["ServerPowerDrawKva"])
    if data.get("ServerWeightLbs") is not None:
        out["server_weight_lbs"] = float(data["ServerWeightLbs"])
    if data.get("ServerHeightInches") is not None:
        out["server_height_inches"] = float(data["ServerHeightInches"])
    if data.get("ServerWidthInches") is not None:
        out["server_width_inches"] = float(data["ServerWidthInches"])
    if data.get("ServerDepthInches") is not None:
        out["server_depth_inches"] = float(data["ServerDepthInches"])
    if data.get("RackUnitHeight") is not None:
        import capo_outposts.types.rack_unit_height

        out["rack_unit_height"] = (
            capo_outposts.types.rack_unit_height._deserialize_json(
                data["RackUnitHeight"]
            )
        )
    if data.get("EC2Capacities") is not None:
        import capo_outposts.types.ec2_capacity_list_definition

        out["ec2_capacities"] = (
            capo_outposts.types.ec2_capacity_list_definition._deserialize_json(
                data["EC2Capacities"]
            )
        )
    return out
