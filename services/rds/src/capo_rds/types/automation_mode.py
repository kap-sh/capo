"""Generated from Smithy shape ``com.amazonaws.rds#AutomationMode``."""

from typing import Literal, TypeAlias, cast

from capo_rds._protocol.xml import Element

AutomationMode: TypeAlias = Literal[
    "full",
    "all-paused",
]


# --- awsQuery ser/de ---
def _to_query_text(value: AutomationMode) -> str:
    return value


def _from_query_text(text: str) -> AutomationMode:
    return cast(AutomationMode, text)


def _serialize_query(
    value: AutomationMode, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> AutomationMode:
    return _from_query_text(el.text or "")
