"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#Timestamp``."""

import datetime
from typing import TypeAlias

from capo_elastic_beanstalk._protocol.xml import Element

Timestamp: TypeAlias = datetime.datetime


# --- awsQuery ser/de ---
def from_query_text(text: str) -> Timestamp:
    return datetime.datetime.fromisoformat(text.replace("Z", "+00:00"))


def deserialize_query(el: Element) -> Timestamp:
    return from_query_text(el.text or "")
