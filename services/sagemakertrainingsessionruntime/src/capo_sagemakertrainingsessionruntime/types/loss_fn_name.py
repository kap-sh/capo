"""Generated from Smithy shape ``com.amazonaws.sagemakertrainingsessionruntime#LossFnName``."""

from typing import Literal, TypeAlias

LossFnName: TypeAlias = Literal[
    "cross_entropy",
    "importance_sampling",
    "ppo",
    "cispo",
]


# --- restJson1 ser/de ---
def _serialize_json(value: LossFnName) -> str:
    return value
