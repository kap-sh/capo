"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#MatchPrincipalEntries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.match_principal_entry

MatchPrincipalEntries: TypeAlias = list[
    "capo_bedrock_agentcore_control.types.match_principal_entry.MatchPrincipalEntry"
]


# --- restJson1 ser/de ---
def _serialize_json(value: MatchPrincipalEntries) -> list:
    import capo_bedrock_agentcore_control.types.match_principal_entry

    out: list = []
    for item in value:
        out.append(
            capo_bedrock_agentcore_control.types.match_principal_entry._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> MatchPrincipalEntries:
    import capo_bedrock_agentcore_control.types.match_principal_entry

    out: MatchPrincipalEntries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_bedrock_agentcore_control.types.match_principal_entry._deserialize_json(
                item
            )
        )
    return out
