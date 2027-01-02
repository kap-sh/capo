"""Generated from Smithy shape ``com.amazonaws.ssoadmin#ResourceServerScopes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sso_admin.types.resource_server_scope
    import capo_sso_admin.types.resource_server_scope_details

ResourceServerScopes: TypeAlias = dict[
    "capo_sso_admin.types.resource_server_scope.ResourceServerScope",
    "capo_sso_admin.types.resource_server_scope_details.ResourceServerScopeDetails",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ResourceServerScopes:
    out: ResourceServerScopes = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_sso_admin.types.resource_server_scope_details

        out[key] = (
            capo_sso_admin.types.resource_server_scope_details._deserialize_aws_json_1_1(
                value
            )
        )
    return out
