"""Generated from Smithy shape ``com.amazonaws.ses#LastFreshStart``."""

import datetime
from typing import TypeAlias

from capo_ses._protocol.xml import Element

LastFreshStart: TypeAlias = datetime.datetime


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> LastFreshStart:
    return datetime.datetime.fromisoformat(text.replace("Z", "+00:00"))


def _deserialize_query(el: Element) -> LastFreshStart:
    return _from_query_text(el.text or "")
