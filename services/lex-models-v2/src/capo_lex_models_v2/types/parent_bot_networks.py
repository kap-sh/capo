"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#ParentBotNetworks``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_models_v2.types.parent_bot_network

ParentBotNetworks: TypeAlias = list[
    "capo_lex_models_v2.types.parent_bot_network.ParentBotNetwork"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ParentBotNetworks:
    import capo_lex_models_v2.types.parent_bot_network

    out: ParentBotNetworks = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lex_models_v2.types.parent_bot_network._deserialize_json(item))
    return out
