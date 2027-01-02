"""Generated from Smithy shape ``com.amazonaws.rds#UpgradeRolloutOrder``."""

from typing import Literal, TypeAlias, cast

from capo_rds._protocol.xml import Element

UpgradeRolloutOrder: TypeAlias = Literal[
    "first",
    "second",
    "last",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> UpgradeRolloutOrder:
    return cast(UpgradeRolloutOrder, text)


def _deserialize_query(el: Element) -> UpgradeRolloutOrder:
    return _from_query_text(el.text or "")
