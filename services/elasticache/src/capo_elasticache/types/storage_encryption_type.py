"""Generated from Smithy shape ``com.amazonaws.elasticache#StorageEncryptionType``."""

from typing import Literal, TypeAlias, cast

from capo_elasticache._protocol.xml import Element

StorageEncryptionType: TypeAlias = Literal[
    "none",
    "sse-elasticache",
    "sse-kms",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> StorageEncryptionType:
    return cast(StorageEncryptionType, text)


def deserialize_query(el: Element) -> StorageEncryptionType:
    return from_query_text(el.text or "")
