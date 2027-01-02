"""Generated from Smithy shape ``com.amazonaws.georoutes#RouteLegAdditionalFeatureList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_geo_routes.types.route_leg_additional_feature

RouteLegAdditionalFeatureList: TypeAlias = list[
    "capo_geo_routes.types.route_leg_additional_feature.RouteLegAdditionalFeature"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RouteLegAdditionalFeatureList) -> list:
    import capo_geo_routes.types.route_leg_additional_feature

    out: list = []
    for item in value:
        out.append(
            capo_geo_routes.types.route_leg_additional_feature._serialize_json(item)
        )
    return out


def _redact_sensitive(value: RouteLegAdditionalFeatureList) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)
