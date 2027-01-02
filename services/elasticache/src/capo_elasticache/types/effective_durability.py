"""Generated from Smithy shape ``com.amazonaws.elasticache#EffectiveDurability``."""

from typing import Literal, TypeAlias, cast

from capo_elasticache._protocol.xml import Element

EffectiveDurability: TypeAlias = Literal[
    "async",
    "sync",
    "disabled",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> EffectiveDurability:
    return cast(EffectiveDurability, text)


def _deserialize_query(el: Element) -> EffectiveDurability:
    return _from_query_text(el.text or "")
