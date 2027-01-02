"""Generated from Smithy shape ``com.amazonaws.cloudformation#ListHookResultsTargetType``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

ListHookResultsTargetType: TypeAlias = Literal[
    "CHANGE_SET",
    "STACK",
    "RESOURCE",
    "CLOUD_CONTROL",
]


# --- awsQuery ser/de ---
def _to_query_text(value: ListHookResultsTargetType) -> str:
    return value


def _from_query_text(text: str) -> ListHookResultsTargetType:
    return cast(ListHookResultsTargetType, text)


def _serialize_query(
    value: ListHookResultsTargetType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> ListHookResultsTargetType:
    return _from_query_text(el.text or "")
