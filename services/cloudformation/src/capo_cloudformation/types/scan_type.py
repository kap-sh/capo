"""Generated from Smithy shape ``com.amazonaws.cloudformation#ScanType``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

ScanType: TypeAlias = Literal[
    "FULL",
    "PARTIAL",
]


# --- awsQuery ser/de ---
def _to_query_text(value: ScanType) -> str:
    return value


def _from_query_text(text: str) -> ScanType:
    return cast(ScanType, text)


def _serialize_query(
    value: ScanType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> ScanType:
    return _from_query_text(el.text or "")
