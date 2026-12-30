"""Generated from Smithy shape ``com.amazonaws.elasticache#EffectiveDurability``."""

from typing import Literal, TypeAlias, cast

from capo_elasticache._protocol.xml import Element

EffectiveDurability: TypeAlias = Literal[
    "async",
    "sync",
    "disabled",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> EffectiveDurability:
    return cast(EffectiveDurability, text)


def deserialize_query(el: Element) -> EffectiveDurability:
    return from_query_text(el.text or "")
