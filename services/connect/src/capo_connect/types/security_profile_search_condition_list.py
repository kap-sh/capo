"""Generated from Smithy shape ``com.amazonaws.connect#SecurityProfileSearchConditionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.security_profile_search_criteria

SecurityProfileSearchConditionList: TypeAlias = list[
    "capo_connect.types.security_profile_search_criteria.SecurityProfileSearchCriteria"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SecurityProfileSearchConditionList) -> list:
    import capo_connect.types.security_profile_search_criteria

    out: list = []
    for item in value:
        out.append(
            capo_connect.types.security_profile_search_criteria._serialize_json(item)
        )
    return out
