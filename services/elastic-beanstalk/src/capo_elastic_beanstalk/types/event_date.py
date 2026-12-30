"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#EventDate``."""

import datetime
from typing import TypeAlias

from capo_elastic_beanstalk._protocol.xml import Element

EventDate: TypeAlias = datetime.datetime


# --- awsQuery ser/de ---
def from_query_text(text: str) -> EventDate:
    return datetime.datetime.fromisoformat(text.replace("Z", "+00:00"))


def deserialize_query(el: Element) -> EventDate:
    return from_query_text(el.text or "")
