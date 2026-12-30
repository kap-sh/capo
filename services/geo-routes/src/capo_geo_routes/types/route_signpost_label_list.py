"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteSignpostLabelList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_routes.types.route_signpost_label

RouteSignpostLabelList: TypeAlias = list[
    "capo_geo_routes.types.route_signpost_label.RouteSignpostLabel"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> RouteSignpostLabelList:
    import capo_geo_routes.types.route_signpost_label

    out: RouteSignpostLabelList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_geo_routes.types.route_signpost_label.deserialize_json(item))
    return out


def redact_sensitive(value: RouteSignpostLabelList) -> list[Any]:
    import capo_geo_routes.types.route_signpost_label

    return [
        capo_geo_routes.types.route_signpost_label.redact_sensitive(item)
        for item in value
    ]
