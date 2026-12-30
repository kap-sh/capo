"""Generated from Smithy shape ``com.amazonaws.cloudwatch#MetricWidgetImage``."""

import base64
from typing import TypeAlias

from capo_cloudwatch._protocol.xml import Element

MetricWidgetImage: TypeAlias = bytes


# --- awsJson1_0 ser/de ---
def deserialize_aws_json_1_0(data: str) -> MetricWidgetImage:
    return base64.b64decode(data)


# --- awsQuery ser/de ---
def from_query_text(text: str) -> MetricWidgetImage:
    return base64.b64decode(text)


def deserialize_query(el: Element) -> MetricWidgetImage:
    return from_query_text(el.text or "")


# --- rpcv2Cbor ser/de ---
def deserialize_cbor(data: MetricWidgetImage) -> MetricWidgetImage:
    return data
