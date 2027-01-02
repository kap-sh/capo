"""Generated from Smithy shape ``com.amazonaws.iam#assertionEncryptionModeType``."""

from typing import Literal, TypeAlias, cast

from capo_iam._protocol.xml import Element

assertionEncryptionModeType: TypeAlias = Literal[
    "Required",
    "Allowed",
]


# --- awsQuery ser/de ---
def _to_query_text(value: assertionEncryptionModeType) -> str:
    return value


def _from_query_text(text: str) -> assertionEncryptionModeType:
    return cast(assertionEncryptionModeType, text)


def _serialize_query(
    value: assertionEncryptionModeType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> assertionEncryptionModeType:
    return _from_query_text(el.text or "")
