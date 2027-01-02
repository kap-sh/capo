"""Generated from Smithy shape ``com.amazonaws.cloudformation#PublisherStatus``."""

from typing import Literal, TypeAlias, cast

from capo_cloudformation._protocol.xml import Element

PublisherStatus: TypeAlias = Literal[
    "VERIFIED",
    "UNVERIFIED",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> PublisherStatus:
    return cast(PublisherStatus, text)


def _deserialize_query(el: Element) -> PublisherStatus:
    return _from_query_text(el.text or "")
