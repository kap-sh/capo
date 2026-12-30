"""Generated from Smithy shape ``com.amazonaws.cloudsearch#UpdateTimestamp``."""

import datetime
from typing import TypeAlias

from capo_cloudsearch._protocol.xml import Element

UpdateTimestamp: TypeAlias = datetime.datetime


# --- awsQuery ser/de ---
def from_query_text(text: str) -> UpdateTimestamp:
    return datetime.datetime.fromisoformat(text.replace("Z", "+00:00"))


def deserialize_query(el: Element) -> UpdateTimestamp:
    return from_query_text(el.text or "")
