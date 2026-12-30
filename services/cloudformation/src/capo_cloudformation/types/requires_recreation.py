"""Generated from Smithy shape ``com.amazonaws.cloudformation#RequiresRecreation``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

RequiresRecreation: TypeAlias = Literal[
    "Never",
    "Conditionally",
    "Always",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> RequiresRecreation:
    return cast(RequiresRecreation, text)


def deserialize_query(el: Element) -> RequiresRecreation:
    return from_query_text(el.text or "")
