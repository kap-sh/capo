"""Generated from Smithy shape ``com.amazonaws.ses#InvocationType``."""

from typing import Literal, TypeAlias, cast

from capo_ses._protocol.xml import Element

InvocationType: TypeAlias = Literal[
    "Event",
    "RequestResponse",
]


# --- awsQuery ser/de ---
def _to_query_text(value: InvocationType) -> str:
    return value


def _from_query_text(text: str) -> InvocationType:
    return cast(InvocationType, text)


def _serialize_query(
    value: InvocationType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> InvocationType:
    return _from_query_text(el.text or "")
