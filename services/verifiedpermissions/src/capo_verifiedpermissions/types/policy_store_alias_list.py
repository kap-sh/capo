"""Generated from Smithy shape ``com.amazonaws.verifiedpermissions#PolicyStoreAliasList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_verifiedpermissions.types.policy_store_alias_item

PolicyStoreAliasList: TypeAlias = list[
    "capo_verifiedpermissions.types.policy_store_alias_item.PolicyStoreAliasItem"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> PolicyStoreAliasList:
    import capo_verifiedpermissions.types.policy_store_alias_item

    out: PolicyStoreAliasList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_verifiedpermissions.types.policy_store_alias_item._deserialize_aws_json_1_0(
                item
            )
        )
    return out
