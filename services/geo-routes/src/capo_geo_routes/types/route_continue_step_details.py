"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteContinueStepDetails``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_geo_routes.types.localized_string_list


class RouteContinueStepDetails(TypedDict, closed=True):
    intersection: "capo_geo_routes.types.localized_string_list.LocalizedStringList"
    """<p>Name of the intersection, if applicable to the step.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RouteContinueStepDetails:
    out: RouteContinueStepDetails = {}  # type: ignore[typeddict-item]
    if data.get("Intersection") is not None:
        import capo_geo_routes.types.localized_string_list

        out["intersection"] = (
            capo_geo_routes.types.localized_string_list._deserialize_json(
                data["Intersection"]
            )
        )
    else:
        out["intersection"] = []
    return out


def _redact_sensitive(value: RouteContinueStepDetails) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "intersection" in value:
        import capo_geo_routes.types.localized_string_list

        out["intersection"] = (
            capo_geo_routes.types.localized_string_list._redact_sensitive(
                value["intersection"]
            )
        )
    return out
