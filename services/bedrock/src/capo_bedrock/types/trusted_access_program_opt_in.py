"""Generated from Smithy shape ``com.amazonaws.bedrock#TrustedAccessProgramOptIn``."""

from typing import Literal, TypeAlias, cast

"""<p>Customer preference for a trusted access program. Clients must tolerate unknown values.</p>"""
TrustedAccessProgramOptIn: TypeAlias = Literal[
    "inherit",
    "enabled",
    "disabled",
]


# --- restJson1 ser/de ---
def _serialize_json(value: TrustedAccessProgramOptIn) -> str:
    return value


def _deserialize_json(data: str) -> TrustedAccessProgramOptIn:
    return cast(TrustedAccessProgramOptIn, data)
