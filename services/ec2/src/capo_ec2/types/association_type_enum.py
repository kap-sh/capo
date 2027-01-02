"""Generated from Smithy shape ``com.amazonaws.ec2#AssociationTypeEnum``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

AssociationTypeEnum: TypeAlias = Literal[
    "tag",
    "instance-id",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> AssociationTypeEnum:
    return cast(AssociationTypeEnum, text)


def _deserialize_ec2_query(el: Element) -> AssociationTypeEnum:
    return _from_ec2_query_text(el.text or "")
