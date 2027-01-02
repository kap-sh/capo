"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteTollPaymentSite``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_geo_routes.types.position23


class RouteTollPaymentSite(TypedDict, closed=True):
    name: NotRequired["str"]
    """<p>Name of the payment site.</p>"""
    position: "capo_geo_routes.types.position23.Position23"
    """<p>Position in World Geodetic System (WGS 84) format: [longitude, latitude].</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RouteTollPaymentSite:
    out: RouteTollPaymentSite = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Position") is not None:
        import capo_geo_routes.types.position23

        out["position"] = capo_geo_routes.types.position23._deserialize_json(
            data["Position"]
        )
    else:
        out["position"] = []
    return out


def _redact_sensitive(value: RouteTollPaymentSite) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "position" in value:
        out["position"] = "*** Sensitive Data Redacted ***"
    return out
