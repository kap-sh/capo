"""Generated from Smithy shape ``com.amazonaws.cloudwatch#LastModified``."""

import datetime
from typing import TypeAlias

from capo_cloudwatch._protocol.xml import Element

LastModified: TypeAlias = datetime.datetime


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: float) -> LastModified:
    return datetime.datetime.fromtimestamp(float(data), tz=datetime.timezone.utc)


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> LastModified:
    return datetime.datetime.fromisoformat(text.replace("Z", "+00:00"))


def _deserialize_query(el: Element) -> LastModified:
    return _from_query_text(el.text or "")


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: LastModified) -> LastModified:
    return data
