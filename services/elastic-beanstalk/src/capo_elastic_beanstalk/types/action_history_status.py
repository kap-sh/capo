"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#ActionHistoryStatus``."""

from typing import Literal, TypeAlias, cast

from capo_elastic_beanstalk._protocol.xml import Element

ActionHistoryStatus: TypeAlias = Literal[
    "Completed",
    "Failed",
    "Unknown",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> ActionHistoryStatus:
    return cast(ActionHistoryStatus, text)


def _deserialize_query(el: Element) -> ActionHistoryStatus:
    return _from_query_text(el.text or "")
