"""Generated from Smithy shape ``com.amazonaws.cloudsearch#UpdateTimestamp``."""

import datetime
from typing import TypeAlias

from capo_cloudsearch._protocol.xml import Element

UpdateTimestamp: TypeAlias = datetime.datetime


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> UpdateTimestamp:
    return datetime.datetime.fromisoformat(text.replace("Z", "+00:00"))


def _deserialize_query(el: Element) -> UpdateTimestamp:
    return _from_query_text(el.text or "")
