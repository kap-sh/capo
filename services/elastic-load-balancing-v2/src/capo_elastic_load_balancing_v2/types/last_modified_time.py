"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#LastModifiedTime``."""

import datetime
from typing import TypeAlias

from capo_elastic_load_balancing_v2._protocol.xml import Element

LastModifiedTime: TypeAlias = datetime.datetime


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> LastModifiedTime:
    return datetime.datetime.fromisoformat(text.replace("Z", "+00:00"))


def _deserialize_query(el: Element) -> LastModifiedTime:
    return _from_query_text(el.text or "")
