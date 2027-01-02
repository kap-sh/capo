"""Generated from Smithy shape ``com.amazonaws.cloudformation#Replacement``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

Replacement: TypeAlias = Literal[
    "True",
    "False",
    "Conditional",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> Replacement:
    return cast(Replacement, text)


def _deserialize_query(el: Element) -> Replacement:
    return _from_query_text(el.text or "")
