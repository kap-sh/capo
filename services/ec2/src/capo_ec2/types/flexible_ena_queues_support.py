"""Generated from Smithy shape ``com.amazonaws.ec2#FlexibleEnaQueuesSupport``."""

from typing import Literal, TypeAlias, cast

from capo_ec2._protocol.xml import Element

FlexibleEnaQueuesSupport: TypeAlias = Literal[
    "unsupported",
    "supported",
]


# --- ec2Query ser/de ---
def _from_ec2_query_text(text: str) -> FlexibleEnaQueuesSupport:
    return cast(FlexibleEnaQueuesSupport, text)


def _deserialize_ec2_query(el: Element) -> FlexibleEnaQueuesSupport:
    return _from_ec2_query_text(el.text or "")
