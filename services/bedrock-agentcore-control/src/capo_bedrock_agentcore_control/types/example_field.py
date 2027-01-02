"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#ExampleField``."""

from typing import Literal, TypeAlias

"""<p> A field that a dataset example can have. </p>"""
ExampleField: TypeAlias = Literal[
    "TURNS",
    "INPUT",
    "ACTOR_PROFILE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: ExampleField) -> str:
    return value
