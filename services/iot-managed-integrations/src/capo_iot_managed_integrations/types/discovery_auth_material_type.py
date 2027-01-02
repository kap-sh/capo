"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#DiscoveryAuthMaterialType``."""

from typing import Literal, TypeAlias

DiscoveryAuthMaterialType: TypeAlias = Literal["ZWAVE_INSTALL_CODE",]


# --- restJson1 ser/de ---
def _serialize_json(value: DiscoveryAuthMaterialType) -> str:
    return value
