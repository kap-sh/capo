"""Generated from Smithy shape ``com.amazonaws.glacier#VaultList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glacier.types.describe_vault_output

VaultList: TypeAlias = list[
    "capo_glacier.types.describe_vault_output.DescribeVaultOutput"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> VaultList:
    import capo_glacier.types.describe_vault_output

    out: VaultList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glacier.types.describe_vault_output._deserialize_json(item))
    return out
