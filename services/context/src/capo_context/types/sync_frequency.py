"""Generated from Smithy shape ``com.amazonaws.context#SyncFrequency``."""

from typing import Literal, TypeAlias, cast

SyncFrequency: TypeAlias = Literal[
    "HOURLY",
    "DAILY",
    "WEEKLY",
    "MONTHLY",
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SyncFrequency) -> str:
    return value


def _deserialize_cbor(data: str) -> SyncFrequency:
    return cast(SyncFrequency, data)
