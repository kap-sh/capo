"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#GuardrailContextualGroundingFilterType``."""

from typing import Literal, TypeAlias, cast

GuardrailContextualGroundingFilterType: TypeAlias = Literal[
    "GROUNDING",
    "RELEVANCE",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> GuardrailContextualGroundingFilterType:
    return cast(GuardrailContextualGroundingFilterType, data)
