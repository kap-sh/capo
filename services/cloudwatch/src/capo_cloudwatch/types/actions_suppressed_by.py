"""Generated from Smithy shape ``com.amazonaws.cloudwatch#ActionsSuppressedBy``."""

from typing import Literal, TypeAlias, cast

from capo_cloudwatch._protocol.xml import Element

ActionsSuppressedBy: TypeAlias = Literal[
    "WaitPeriod",
    "ExtensionPeriod",
    "Alarm",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: str) -> ActionsSuppressedBy:
    return cast(ActionsSuppressedBy, data)


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> ActionsSuppressedBy:
    return cast(ActionsSuppressedBy, text)


def _deserialize_query(el: Element) -> ActionsSuppressedBy:
    return _from_query_text(el.text or "")


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> ActionsSuppressedBy:
    return cast(ActionsSuppressedBy, data)
