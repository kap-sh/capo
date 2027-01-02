"""Generated from Smithy shape ``com.amazonaws.cloudformation#RequiresRecreation``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

RequiresRecreation: TypeAlias = Literal[
    "Never",
    "Conditionally",
    "Always",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> RequiresRecreation:
    return cast(RequiresRecreation, text)


def _deserialize_query(el: Element) -> RequiresRecreation:
    return _from_query_text(el.text or "")
