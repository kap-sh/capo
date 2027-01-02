"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#ActionType``."""

from typing import Literal, TypeAlias, cast

from capo_elastic_beanstalk._protocol.xml import Element

ActionType: TypeAlias = Literal[
    "InstanceRefresh",
    "PlatformUpdate",
    "Unknown",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> ActionType:
    return cast(ActionType, text)


def _deserialize_query(el: Element) -> ActionType:
    return _from_query_text(el.text or "")
