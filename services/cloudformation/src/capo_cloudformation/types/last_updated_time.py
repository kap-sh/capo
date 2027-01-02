"""Generated from Smithy shape ``com.amazonaws.cloudformation#LastUpdatedTime``."""

import datetime
from typing import TypeAlias

from capo_cloudformation._protocol.xml import Element

LastUpdatedTime: TypeAlias = datetime.datetime


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> LastUpdatedTime:
    return datetime.datetime.fromisoformat(text.replace("Z", "+00:00"))


def _deserialize_query(el: Element) -> LastUpdatedTime:
    return _from_query_text(el.text or "")
