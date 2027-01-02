"""Generated from Smithy shape ``com.amazonaws.appstream#StorageConnectorAuthentication``."""

from typing import Literal, TypeAlias, cast

"""<p>Specifies whether users' cloud storage authentication persists across streaming sessions.</p>"""
StorageConnectorAuthentication: TypeAlias = Literal[
    "FORCE_REAUTHENTICATION",
    "REUSE_CREDENTIALS",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StorageConnectorAuthentication) -> str:
    return value


def _deserialize_aws_json_1_1(data: str) -> StorageConnectorAuthentication:
    return cast(StorageConnectorAuthentication, data)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: StorageConnectorAuthentication) -> str:
    return value


def _deserialize_cbor(data: str) -> StorageConnectorAuthentication:
    return cast(StorageConnectorAuthentication, data)
