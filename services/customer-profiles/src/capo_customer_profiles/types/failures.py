"""Generated from Smithy shape ``com.amazonaws.customerprofiles#Failures``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_customer_profiles.types.profile_query_failures

Failures: TypeAlias = list[
    "capo_customer_profiles.types.profile_query_failures.ProfileQueryFailures"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Failures:
    import capo_customer_profiles.types.profile_query_failures

    out: Failures = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_customer_profiles.types.profile_query_failures._deserialize_json(item)
        )
    return out
