"""Generated from Smithy shape ``com.amazonaws.mediaconnect#UpdateRouterOutputRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.fabric_configuration
    import capo_mediaconnect.types.maintenance_configuration
    import capo_mediaconnect.types.router_output_arn
    import capo_mediaconnect.types.router_output_configuration
    import capo_mediaconnect.types.router_output_processors
    import capo_mediaconnect.types.router_output_tier
    import capo_mediaconnect.types.routing_scope


class UpdateRouterOutputRequest(TypedDict, closed=True):
    arn: "capo_mediaconnect.types.router_output_arn.RouterOutputArn"
    """<p>The Amazon Resource Name (ARN) of the router output that you want to update.</p>"""
    name: NotRequired["str"]
    """<p>The updated name for the router output.</p>"""
    configuration: NotRequired[
        "capo_mediaconnect.types.router_output_configuration.RouterOutputConfiguration"
    ]
    """<p>The updated configuration settings for the router output. Changing the type of the configuration is not supported.</p>"""
    maximum_bitrate: NotRequired["int"]
    """<p>The updated maximum bitrate for the router output.</p>"""
    routing_scope: NotRequired["capo_mediaconnect.types.routing_scope.RoutingScope"]
    """<p>Specifies whether the router output can take inputs that are in different Regions. REGIONAL (default) - can only take inputs from same Region. GLOBAL - can take inputs from any Region.</p>"""
    tier: NotRequired["capo_mediaconnect.types.router_output_tier.RouterOutputTier"]
    """<p>The updated tier level for the router output. The tier sets the maximum bitrate, in Mbps, for the router output. Valid values include the following:</p> <ul> <li> <p> <code>OUTPUT_20</code> – 20 Mbps</p> </li> <li> <p> <code>OUTPUT_50</code> – 50 Mbps</p> </li> <li> <p> <code>OUTPUT_100</code> – 100 Mbps</p> </li> <li> <p> <code>OUTPUT_250</code> – 250 Mbps</p> </li> <li> <p> <code>OUTPUT_500</code> – 500 Mbps</p> </li> </ul> <p>The 250 Mbps and 500 Mbps tiers are high-bitrate tiers that support TR-07 (JPEG XS) workflows.</p>"""
    maintenance_configuration: NotRequired[
        "capo_mediaconnect.types.maintenance_configuration.MaintenanceConfiguration"
    ]
    """<p>The updated maintenance configuration settings for the router output, including any changes to preferred maintenance windows and schedules.</p>"""
    fabric_configuration: NotRequired[
        "capo_mediaconnect.types.fabric_configuration.FabricConfiguration"
    ]
    """<p>The updated fabric configuration settings for the router output. You cannot update the fabric configuration while the output has an active route. You must unroute the output before updating the fabric configuration.</p>"""
    processors: NotRequired[
        "capo_mediaconnect.types.router_output_processors.RouterOutputProcessors"
    ]
    """<p>The updated processor settings for the router output. When you update the processors, include every setting that you want to keep. MediaConnect resets the settings that you don't specify to their defaults.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateRouterOutputRequest) -> dict:
    out: dict = {}
    if "name" in value:
        out["name"] = value["name"]
    if "configuration" in value:
        import capo_mediaconnect.types.router_output_configuration

        out["configuration"] = (
            capo_mediaconnect.types.router_output_configuration.serialize_json(
                value["configuration"]
            )
        )
    if "maximum_bitrate" in value:
        out["maximumBitrate"] = value["maximum_bitrate"]
    if "routing_scope" in value:
        import capo_mediaconnect.types.routing_scope

        out["routingScope"] = capo_mediaconnect.types.routing_scope.serialize_json(
            value["routing_scope"]
        )
    if "tier" in value:
        import capo_mediaconnect.types.router_output_tier

        out["tier"] = capo_mediaconnect.types.router_output_tier.serialize_json(
            value["tier"]
        )
    if "maintenance_configuration" in value:
        import capo_mediaconnect.types.maintenance_configuration

        out["maintenanceConfiguration"] = (
            capo_mediaconnect.types.maintenance_configuration.serialize_json(
                value["maintenance_configuration"]
            )
        )
    if "fabric_configuration" in value:
        import capo_mediaconnect.types.fabric_configuration

        out["fabricConfiguration"] = (
            capo_mediaconnect.types.fabric_configuration.serialize_json(
                value["fabric_configuration"]
            )
        )
    if "processors" in value:
        import capo_mediaconnect.types.router_output_processors

        out["processors"] = (
            capo_mediaconnect.types.router_output_processors.serialize_json(
                value["processors"]
            )
        )
    return out


def deserialize_json(data: dict) -> UpdateRouterOutputRequest:
    out: UpdateRouterOutputRequest = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    else:
        out["arn"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("configuration") is not None:
        import capo_mediaconnect.types.router_output_configuration

        out["configuration"] = (
            capo_mediaconnect.types.router_output_configuration.deserialize_json(
                data["configuration"]
            )
        )
    if data.get("maximumBitrate") is not None:
        out["maximum_bitrate"] = data["maximumBitrate"]
    if data.get("routingScope") is not None:
        import capo_mediaconnect.types.routing_scope

        out["routing_scope"] = capo_mediaconnect.types.routing_scope.deserialize_json(
            data["routingScope"]
        )
    if data.get("tier") is not None:
        import capo_mediaconnect.types.router_output_tier

        out["tier"] = capo_mediaconnect.types.router_output_tier.deserialize_json(
            data["tier"]
        )
    if data.get("maintenanceConfiguration") is not None:
        import capo_mediaconnect.types.maintenance_configuration

        out["maintenance_configuration"] = (
            capo_mediaconnect.types.maintenance_configuration.deserialize_json(
                data["maintenanceConfiguration"]
            )
        )
    if data.get("fabricConfiguration") is not None:
        import capo_mediaconnect.types.fabric_configuration

        out["fabric_configuration"] = (
            capo_mediaconnect.types.fabric_configuration.deserialize_json(
                data["fabricConfiguration"]
            )
        )
    if data.get("processors") is not None:
        import capo_mediaconnect.types.router_output_processors

        out["processors"] = (
            capo_mediaconnect.types.router_output_processors.deserialize_json(
                data["processors"]
            )
        )
    return out
