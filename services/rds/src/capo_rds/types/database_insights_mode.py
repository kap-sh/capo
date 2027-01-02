"""Generated from Smithy shape ``com.amazonaws.rds#DatabaseInsightsMode``."""

from typing import Literal, TypeAlias, cast

from capo_rds._protocol.xml import Element

DatabaseInsightsMode: TypeAlias = Literal[
    "standard",
    "advanced",
]


# --- awsQuery ser/de ---
def _to_query_text(value: DatabaseInsightsMode) -> str:
    return value


def _from_query_text(text: str) -> DatabaseInsightsMode:
    return cast(DatabaseInsightsMode, text)


def _serialize_query(
    value: DatabaseInsightsMode, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> DatabaseInsightsMode:
    return _from_query_text(el.text or "")
