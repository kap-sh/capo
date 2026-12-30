"""Generated from Smithy shape ``com.amazonaws.rds#StorageEncryptionType``."""

from typing import Literal, TypeAlias, cast

from capo_rds._protocol.xml import Element

StorageEncryptionType: TypeAlias = Literal[
    "none",
    "sse-kms",
    "sse-rds",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> StorageEncryptionType:
    return cast(StorageEncryptionType, text)


def deserialize_query(el: Element) -> StorageEncryptionType:
    return from_query_text(el.text or "")
