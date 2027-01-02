"""Generated from Smithy shape ``com.amazonaws.cloudformation#Capability``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

Capability: TypeAlias = Literal[
    "CAPABILITY_IAM",
    "CAPABILITY_NAMED_IAM",
    "CAPABILITY_AUTO_EXPAND",
]


# --- awsQuery ser/de ---
def _to_query_text(value: Capability) -> str:
    return value


def _from_query_text(text: str) -> Capability:
    return cast(Capability, text)


def _serialize_query(
    value: Capability, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> Capability:
    return _from_query_text(el.text or "")
