"""Generated from Smithy shape ``com.amazonaws.georoutes#WaypointOptimizationSideOfStreetOptions``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_geo_routes.types.position
    import capo_geo_routes.types.side_of_street_matching_strategy


class WaypointOptimizationSideOfStreetOptions(TypedDict, closed=True):
    position: "capo_geo_routes.types.position.Position"
    """<p>Position in World Geodetic System (WGS 84) format: [longitude, latitude].</p>"""
    use_with: NotRequired[
        "capo_geo_routes.types.side_of_street_matching_strategy.SideOfStreetMatchingStrategy"
    ]
    """<p>Strategy that defines when the side of street position should be used. AnyStreet will always use the provided position.</p> <p>Default value: <code>DividedStreetOnly</code> </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: WaypointOptimizationSideOfStreetOptions) -> dict:
    out: dict = {}
    import capo_geo_routes.types.position

    out["Position"] = capo_geo_routes.types.position._serialize_json(value["position"])
    if "use_with" in value:
        import capo_geo_routes.types.side_of_street_matching_strategy

        out["UseWith"] = (
            capo_geo_routes.types.side_of_street_matching_strategy._serialize_json(
                value["use_with"]
            )
        )
    return out


def _redact_sensitive(value: WaypointOptimizationSideOfStreetOptions) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "position" in value:
        out["position"] = "*** Sensitive Data Redacted ***"
    return out
