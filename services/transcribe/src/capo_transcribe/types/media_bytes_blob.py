"""Generated from Smithy shape ``com.amazonaws.transcribe#MediaBytesBlob``."""

import base64
from typing import TypeAlias

MediaBytesBlob: TypeAlias = bytes


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: MediaBytesBlob) -> str:
    return base64.b64encode(value).decode("ascii")


def deserialize_aws_json_1_1(data: str) -> MediaBytesBlob:
    return base64.b64decode(data)


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: MediaBytesBlob) -> MediaBytesBlob:
    return value


def deserialize_cbor(data: MediaBytesBlob) -> MediaBytesBlob:
    return data
