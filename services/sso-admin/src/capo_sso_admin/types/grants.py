"""Generated from Smithy shape ``com.amazonaws.ssoadmin#Grants``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sso_admin.types.grant_item

Grants: TypeAlias = list["capo_sso_admin.types.grant_item.GrantItem"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Grants:
    import capo_sso_admin.types.grant_item

    out: Grants = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sso_admin.types.grant_item._deserialize_aws_json_1_1(item))
    return out
