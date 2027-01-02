"""Generated from Smithy shape ``com.amazonaws.elasticache#TransitEncryptionMode``."""

from typing import Literal, TypeAlias, cast

from capo_elasticache._protocol.xml import Element

TransitEncryptionMode: TypeAlias = Literal[
    "preferred",
    "required",
]


# --- awsQuery ser/de ---
def _to_query_text(value: TransitEncryptionMode) -> str:
    return value


def _from_query_text(text: str) -> TransitEncryptionMode:
    return cast(TransitEncryptionMode, text)


def _serialize_query(
    value: TransitEncryptionMode, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> TransitEncryptionMode:
    return _from_query_text(el.text or "")
