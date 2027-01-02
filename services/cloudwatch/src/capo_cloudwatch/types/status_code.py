"""Generated from Smithy shape ``com.amazonaws.cloudwatch#StatusCode``."""

from typing import Literal, TypeAlias, cast

from capo_cloudwatch._protocol.xml import Element

StatusCode: TypeAlias = Literal[
    "Complete",
    "InternalError",
    "PartialData",
    "Forbidden",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: str) -> StatusCode:
    return cast(StatusCode, data)


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> StatusCode:
    return cast(StatusCode, text)


def _deserialize_query(el: Element) -> StatusCode:
    return _from_query_text(el.text or "")


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> StatusCode:
    return cast(StatusCode, data)
