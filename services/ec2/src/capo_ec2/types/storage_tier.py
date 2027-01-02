"""Generated from Smithy shape ``com.amazonaws.ec2#StorageTier``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

StorageTier: TypeAlias = Literal[
    "archive",
    "standard",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> StorageTier:
    return cast(StorageTier, text)


def _deserialize_ec2_query(el: Element) -> StorageTier:
    return _from_ec2_query_text(el.text or "")
