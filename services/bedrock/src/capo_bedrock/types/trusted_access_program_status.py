"""Generated from Smithy shape ``com.amazonaws.bedrock#TrustedAccessProgramStatus``."""

from typing import Literal, TypeAlias, cast

"""<p>Resolved participation status for a trusted access program. Clients must tolerate unknown values.</p>"""
TrustedAccessProgramStatus: TypeAlias = Literal[
    "requestable",
    "eligible",
    "enabled",
    "disabled",
    "revoked",
]


# --- restJson1 ser/de ---
def serialize_json(value: TrustedAccessProgramStatus) -> str:
    return value


def deserialize_json(data: str) -> TrustedAccessProgramStatus:
    return cast(TrustedAccessProgramStatus, data)
