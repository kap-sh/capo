"""Generated from Smithy shape ``com.amazonaws.customerprofiles#Profiles``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_customer_profiles.types.profile_query_result

Profiles: TypeAlias = list[
    "capo_customer_profiles.types.profile_query_result.ProfileQueryResult"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Profiles:
    import capo_customer_profiles.types.profile_query_result

    out: Profiles = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_customer_profiles.types.profile_query_result._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: Profiles) -> list[Any]:
    import capo_customer_profiles.types.profile_query_result

    return [
        capo_customer_profiles.types.profile_query_result._redact_sensitive(item)
        for item in value
    ]
