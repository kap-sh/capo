"""Generated from Smithy shape ``com.amazonaws.bedrock#TrustedAccessProgramScope``."""

from typing import Literal, TypeAlias, cast

"""<p>Scope supplying a trusted access decision. Clients must tolerate unknown values.</p>"""
TrustedAccessProgramScope: TypeAlias = Literal[
    "organization",
    "account",
    "project",
    "program_default",
]


# --- restJson1 ser/de ---
def serialize_json(value: TrustedAccessProgramScope) -> str:
    return value


def deserialize_json(data: str) -> TrustedAccessProgramScope:
    return cast(TrustedAccessProgramScope, data)
