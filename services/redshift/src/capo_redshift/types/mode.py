"""Generated from Smithy shape ``com.amazonaws.redshift#Mode``."""

from typing import Literal, TypeAlias, cast

from capo_redshift._protocol.xml import Element

Mode: TypeAlias = Literal[
    "standard",
    "high-performance",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> Mode:
    return cast(Mode, text)


def deserialize_query(el: Element) -> Mode:
    return from_query_text(el.text or "")
