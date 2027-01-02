"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#SampleTimestamp``."""

import datetime
from typing import TypeAlias

from capo_elastic_beanstalk._protocol.xml import Element

SampleTimestamp: TypeAlias = datetime.datetime


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> SampleTimestamp:
    return datetime.datetime.fromisoformat(text.replace("Z", "+00:00"))


def _deserialize_query(el: Element) -> SampleTimestamp:
    return _from_query_text(el.text or "")
