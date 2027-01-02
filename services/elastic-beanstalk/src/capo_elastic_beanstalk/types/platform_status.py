"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#PlatformStatus``."""

from typing import Literal, TypeAlias, cast

from capo_elastic_beanstalk._protocol.xml import Element

PlatformStatus: TypeAlias = Literal[
    "Creating",
    "Failed",
    "Ready",
    "Deleting",
    "Deleted",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> PlatformStatus:
    return cast(PlatformStatus, text)


def _deserialize_query(el: Element) -> PlatformStatus:
    return _from_query_text(el.text or "")
