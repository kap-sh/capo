"""Generated from Smithy shape ``com.amazonaws.elasticache#StorageEncryptionType``."""

from typing import Literal, TypeAlias, cast

from capo_elasticache._protocol.xml import Element

StorageEncryptionType: TypeAlias = Literal[
    "none",
    "sse-elasticache",
    "sse-kms",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> StorageEncryptionType:
    return cast(StorageEncryptionType, text)


def _deserialize_query(el: Element) -> StorageEncryptionType:
    return _from_query_text(el.text or "")
