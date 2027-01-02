"""Generated from Smithy shape ``com.amazonaws.rds#StorageEncryptionType``."""

from typing import Literal, TypeAlias, cast

from capo_rds._protocol.xml import Element

StorageEncryptionType: TypeAlias = Literal[
    "none",
    "sse-kms",
    "sse-rds",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> StorageEncryptionType:
    return cast(StorageEncryptionType, text)


def _deserialize_query(el: Element) -> StorageEncryptionType:
    return _from_query_text(el.text or "")
