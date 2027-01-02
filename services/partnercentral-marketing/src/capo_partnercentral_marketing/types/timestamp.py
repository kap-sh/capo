"""Generated from Smithy shape ``com.amazonaws.partnercentralmarketing#Timestamp``."""

import datetime
from typing import TypeAlias

"""Timestamp shape."""
Timestamp: TypeAlias = datetime.datetime


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: Timestamp) -> Timestamp:
    return value


def _deserialize_cbor(data: Timestamp) -> Timestamp:
    return data
