"""Generated from Smithy shape ``com.amazonaws.cloudwatch#LastModified``."""

import datetime
from typing import TypeAlias

from capo_cloudwatch._protocol.xml import Element

LastModified: TypeAlias = datetime.datetime


# --- awsJson1_0 ser/de ---
def deserialize_aws_json_1_0(data: float) -> LastModified:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)


# --- awsQuery ser/de ---
def from_query_text(text: str) -> LastModified:
    return datetime.datetime.fromisoformat(text.replace("Z", "+00:00"))


def deserialize_query(el: Element) -> LastModified:
    return from_query_text(el.text or "")


# --- rpcv2Cbor ser/de ---
def deserialize_cbor(data: LastModified) -> LastModified:
    return data
