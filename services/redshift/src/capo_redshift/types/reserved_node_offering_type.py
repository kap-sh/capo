"""Generated from Smithy shape ``com.amazonaws.redshift#ReservedNodeOfferingType``."""

from typing import Literal, TypeAlias, cast

from capo_redshift._protocol.xml import Element

ReservedNodeOfferingType: TypeAlias = Literal[
    "Regular",
    "Upgradable",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> ReservedNodeOfferingType:
    return cast(ReservedNodeOfferingType, text)


def _deserialize_query(el: Element) -> ReservedNodeOfferingType:
    return _from_query_text(el.text or "")
