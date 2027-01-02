"""Generated from Smithy shape ``com.amazonaws.cloudformation#DeletionTime``."""

import datetime
from typing import TypeAlias

from capo_cloudformation._protocol.xml import Element

DeletionTime: TypeAlias = datetime.datetime


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> DeletionTime:
    return datetime.datetime.fromisoformat(text.replace("Z", "+00:00"))


def _deserialize_query(el: Element) -> DeletionTime:
    return _from_query_text(el.text or "")
