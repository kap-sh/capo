"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#ActionType``."""

from typing import Literal, TypeAlias, cast

from capo_elastic_beanstalk._protocol.xml import Element

ActionType: TypeAlias = Literal[
    "InstanceRefresh",
    "PlatformUpdate",
    "Unknown",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> ActionType:
    return cast(ActionType, text)


def deserialize_query(el: Element) -> ActionType:
    return from_query_text(el.text or "")
