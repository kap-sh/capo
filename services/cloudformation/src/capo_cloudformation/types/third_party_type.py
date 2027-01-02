"""Generated from Smithy shape ``com.amazonaws.cloudformation#ThirdPartyType``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

ThirdPartyType: TypeAlias = Literal[
    "RESOURCE",
    "MODULE",
    "HOOK",
]


# --- awsQuery ser/de ---
def _to_query_text(value: ThirdPartyType) -> str:
    return value


def _from_query_text(text: str) -> ThirdPartyType:
    return cast(ThirdPartyType, text)


def _serialize_query(
    value: ThirdPartyType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> ThirdPartyType:
    return _from_query_text(el.text or "")
