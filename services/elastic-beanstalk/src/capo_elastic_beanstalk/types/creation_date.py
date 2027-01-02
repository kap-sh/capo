"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#CreationDate``."""

import datetime
from typing import TypeAlias

from capo_elastic_beanstalk._protocol.xml import Element

CreationDate: TypeAlias = datetime.datetime


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> CreationDate:
    return datetime.datetime.fromisoformat(text.replace("Z", "+00:00"))


def _deserialize_query(el: Element) -> CreationDate:
    return _from_query_text(el.text or "")
