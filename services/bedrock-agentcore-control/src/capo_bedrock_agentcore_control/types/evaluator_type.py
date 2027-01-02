"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#EvaluatorType``."""

from typing import Literal, TypeAlias, cast

EvaluatorType: TypeAlias = Literal[
    "Builtin",
    "ThirdParty",
    "Custom",
    "CustomCode",
    "CustomDerived",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> EvaluatorType:
    return cast(EvaluatorType, data)
