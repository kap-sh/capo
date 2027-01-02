"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteAccessPointDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_geo_routes.types.route_accessibility_availability_details


class RouteAccessPointDetails(TypedDict, closed=True):
    accessibility: NotRequired[
        "capo_geo_routes.types.route_accessibility_availability_details.RouteAccessibilityAvailabilityDetails"
    ]
    """<p>Wheelchair accessibility information for the access point.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RouteAccessPointDetails:
    out: RouteAccessPointDetails = {}  # type: ignore[typeddict-item]
    if data.get("Accessibility") is not None:
        import capo_geo_routes.types.route_accessibility_availability_details

        out["accessibility"] = (
            capo_geo_routes.types.route_accessibility_availability_details._deserialize_json(
                data["Accessibility"]
            )
        )
    return out
