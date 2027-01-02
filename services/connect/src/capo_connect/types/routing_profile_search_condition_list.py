"""Generated from Smithy shape ``com.amazonaws.connect#RoutingProfileSearchConditionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.routing_profile_search_criteria

RoutingProfileSearchConditionList: TypeAlias = list[
    "capo_connect.types.routing_profile_search_criteria.RoutingProfileSearchCriteria"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RoutingProfileSearchConditionList) -> list:
    import capo_connect.types.routing_profile_search_criteria

    out: list = []
    for item in value:
        out.append(
            capo_connect.types.routing_profile_search_criteria._serialize_json(item)
        )
    return out
