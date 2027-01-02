"""Generated from Smithy shape ``com.amazonaws.batch#EFSAuthorizationConfigIAM``."""

from typing import Literal, TypeAlias, cast

EFSAuthorizationConfigIAM: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- restJson1 ser/de ---
def _serialize_json(value: EFSAuthorizationConfigIAM) -> str:
    return value


def _deserialize_json(data: str) -> EFSAuthorizationConfigIAM:
    return cast(EFSAuthorizationConfigIAM, data)
