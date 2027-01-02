"""Generated from Smithy shape ``com.amazonaws.sts#dateType``."""

import datetime
from typing import TypeAlias

from capo_sts._protocol.xml import Element

dateType: TypeAlias = datetime.datetime


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> dateType:
    return datetime.datetime.fromisoformat(text.replace("Z", "+00:00"))


def _deserialize_query(el: Element) -> dateType:
    return _from_query_text(el.text or "")
