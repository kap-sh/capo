"""Generated from Smithy shape ``com.amazonaws.cloudformation#CreationTime``."""

import datetime
from typing import TypeAlias

from capo_cloudformation._protocol.xml import Element

CreationTime: TypeAlias = datetime.datetime


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> CreationTime:
    return datetime.datetime.fromisoformat(text.replace("Z", "+00:00"))


def _deserialize_query(el: Element) -> CreationTime:
    return _from_query_text(el.text or "")
