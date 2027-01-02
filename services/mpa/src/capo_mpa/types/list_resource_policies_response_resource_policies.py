"""Generated from Smithy shape ``com.amazonaws.mpa#ListResourcePoliciesResponseResourcePolicies``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mpa.types.list_resource_policies_response_resource_policy

ListResourcePoliciesResponseResourcePolicies: TypeAlias = list[
    "capo_mpa.types.list_resource_policies_response_resource_policy.ListResourcePoliciesResponseResourcePolicy"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ListResourcePoliciesResponseResourcePolicies:
    import capo_mpa.types.list_resource_policies_response_resource_policy

    out: ListResourcePoliciesResponseResourcePolicies = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mpa.types.list_resource_policies_response_resource_policy._deserialize_json(
                item
            )
        )
    return out
