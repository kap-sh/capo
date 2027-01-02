"""Generated from Smithy shape ``com.amazonaws.lambda#AliasList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lambda.types.alias_configuration

AliasList: TypeAlias = list["capo_lambda.types.alias_configuration.AliasConfiguration"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AliasList:
    import capo_lambda.types.alias_configuration

    out: AliasList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lambda.types.alias_configuration._deserialize_json(item))
    return out
