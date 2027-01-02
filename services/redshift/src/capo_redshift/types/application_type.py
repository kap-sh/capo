"""Generated from Smithy shape ``com.amazonaws.redshift#ApplicationType``."""

from typing import Literal, TypeAlias, cast

from capo_redshift._protocol.xml import Element

ApplicationType: TypeAlias = Literal[
    "None",
    "Lakehouse",
]


# --- awsQuery ser/de ---
def _to_query_text(value: ApplicationType) -> str:
    return value


def _from_query_text(text: str) -> ApplicationType:
    return cast(ApplicationType, text)


def _serialize_query(
    value: ApplicationType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> ApplicationType:
    return _from_query_text(el.text or "")
