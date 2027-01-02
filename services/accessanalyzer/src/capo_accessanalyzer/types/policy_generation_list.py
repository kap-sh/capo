"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#PolicyGenerationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_accessanalyzer.types.policy_generation

PolicyGenerationList: TypeAlias = list[
    "capo_accessanalyzer.types.policy_generation.PolicyGeneration"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PolicyGenerationList:
    import capo_accessanalyzer.types.policy_generation

    out: PolicyGenerationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_accessanalyzer.types.policy_generation._deserialize_json(item))
    return out
