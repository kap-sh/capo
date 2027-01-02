"""Generated from Smithy shape ``com.amazonaws.elasticache#SlaMet``."""

from typing import Literal, TypeAlias, cast

from capo_elasticache._protocol.xml import Element

SlaMet: TypeAlias = Literal[
    "yes",
    "no",
    "n/a",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> SlaMet:
    return cast(SlaMet, text)


def _deserialize_query(el: Element) -> SlaMet:
    return _from_query_text(el.text or "")
