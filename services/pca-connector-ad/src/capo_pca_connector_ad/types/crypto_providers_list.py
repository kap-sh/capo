"""Generated from Smithy shape ``com.amazonaws.pcaconnectorad#CryptoProvidersList``."""

from typing import TypeAlias

CryptoProvidersList: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _serialize_json(value: CryptoProvidersList) -> list:
    return list(value)


def _deserialize_json(data: list) -> CryptoProvidersList:
    return [item for item in data if item is not None]
