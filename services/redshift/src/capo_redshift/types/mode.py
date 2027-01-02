"""Generated from Smithy shape ``com.amazonaws.redshift#Mode``."""

from typing import Literal, TypeAlias, cast

from capo_redshift._protocol.xml import Element

Mode: TypeAlias = Literal[
    "standard",
    "high-performance",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> Mode:
    return cast(Mode, text)


def _deserialize_query(el: Element) -> Mode:
    return _from_query_text(el.text or "")
