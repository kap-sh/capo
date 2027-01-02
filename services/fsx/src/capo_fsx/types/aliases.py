"""Generated from Smithy shape ``com.amazonaws.fsx#Aliases``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fsx.types.alias

Aliases: TypeAlias = list["capo_fsx.types.alias.Alias"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Aliases:
    import capo_fsx.types.alias

    out: Aliases = []
    for item in data:
        if item is None:
            continue
        out.append(capo_fsx.types.alias._deserialize_aws_json_1_1(item))
    return out
