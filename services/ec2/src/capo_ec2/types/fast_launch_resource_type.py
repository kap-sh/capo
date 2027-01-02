"""Generated from Smithy shape ``com.amazonaws.ec2#FastLaunchResourceType``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

FastLaunchResourceType: TypeAlias = Literal["snapshot",]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> FastLaunchResourceType:
    return cast(FastLaunchResourceType, text)


def _deserialize_ec2_query(el: Element) -> FastLaunchResourceType:
    return _from_ec2_query_text(el.text or "")
