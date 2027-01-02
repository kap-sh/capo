"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteSpanAdditionalFeatureList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_geo_routes.types.route_span_additional_feature

RouteSpanAdditionalFeatureList: TypeAlias = list[
    "capo_geo_routes.types.route_span_additional_feature.RouteSpanAdditionalFeature"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RouteSpanAdditionalFeatureList) -> list:
    import capo_geo_routes.types.route_span_additional_feature

    out: list = []
    for item in value:
        out.append(
            capo_geo_routes.types.route_span_additional_feature._serialize_json(item)
        )
    return out
