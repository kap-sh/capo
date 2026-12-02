"""Generated from Smithy shape ``com.amazonaws.networkmanager#SseLicenseModel``."""

from typing import Literal, TypeAlias, cast

SseLicenseModel: TypeAlias = Literal[
    "BRING_YOUR_OWN_LICENSE",
    "AWS_MARKETPLACE",
]


# --- restJson1 ser/de ---
def serialize_json(value: SseLicenseModel) -> str:
    return value


def deserialize_json(data: str) -> SseLicenseModel:
    return cast(SseLicenseModel, data)
