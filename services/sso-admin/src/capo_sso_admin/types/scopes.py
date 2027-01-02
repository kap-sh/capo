"""Generated from Smithy shape ``com.amazonaws.ssoadmin#Scopes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sso_admin.types.scope_details

Scopes: TypeAlias = list["capo_sso_admin.types.scope_details.ScopeDetails"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Scopes:
    import capo_sso_admin.types.scope_details

    out: Scopes = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sso_admin.types.scope_details._deserialize_aws_json_1_1(item))
    return out
