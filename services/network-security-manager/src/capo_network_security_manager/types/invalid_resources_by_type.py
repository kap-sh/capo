"""Generated from Smithy shape ``com.amazonaws.networksecuritymanager#InvalidResourcesByType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_network_security_manager.types.invalid_resource_issue_list
    import capo_network_security_manager.types.scope_resource_type

InvalidResourcesByType: TypeAlias = dict[
    "capo_network_security_manager.types.scope_resource_type.ScopeResourceType",
    "capo_network_security_manager.types.invalid_resource_issue_list.InvalidResourceIssueList",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InvalidResourcesByType:
    out: InvalidResourcesByType = {}
    for key, value in data.items():
        import capo_network_security_manager.types.scope_resource_type

        if value is None:
            continue
        import capo_network_security_manager.types.invalid_resource_issue_list

        out[
            capo_network_security_manager.types.scope_resource_type._deserialize_json(
                key
            )
        ] = capo_network_security_manager.types.invalid_resource_issue_list._deserialize_json(
            value
        )
    return out
