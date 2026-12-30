"""Generated from Smithy shape ``com.amazonaws.rds#UpgradeRolloutOrder``."""

from typing import Literal, TypeAlias, cast

from capo_rds._protocol.xml import Element

UpgradeRolloutOrder: TypeAlias = Literal[
    "first",
    "second",
    "last",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> UpgradeRolloutOrder:
    return cast(UpgradeRolloutOrder, text)


def deserialize_query(el: Element) -> UpgradeRolloutOrder:
    return from_query_text(el.text or "")
