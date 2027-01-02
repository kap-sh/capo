"""Generated from Smithy shape ``com.amazonaws.securityagent#StepName``."""

from typing import Literal, TypeAlias, cast

"""<p>Pentest job step names.</p>"""
StepName: TypeAlias = Literal[
    "PREFLIGHT",
    "STATIC_ANALYSIS",
    "PENTEST",
    "FINALIZING",
    "VALIDATION",
]


# --- restJson1 ser/de ---
def _serialize_json(value: StepName) -> str:
    return value


def _deserialize_json(data: str) -> StepName:
    return cast(StepName, data)
