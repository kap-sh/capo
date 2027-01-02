"""Generated from Smithy shape ``com.amazonaws.ec2#ConnectionNotificationType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

ConnectionNotificationType: TypeAlias = Literal["Topic",]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> ConnectionNotificationType:
    return cast(ConnectionNotificationType, text)


def _deserialize_ec2_query(el: Element) -> ConnectionNotificationType:
    return _from_ec2_query_text(el.text or "")
