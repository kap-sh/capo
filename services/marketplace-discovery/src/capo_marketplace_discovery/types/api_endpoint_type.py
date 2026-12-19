"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#ApiEndpointType``."""

from typing import Literal, TypeAlias, cast

"""<p>Contains the type of behavior for an endpoint URL, indicating whether the URL is a static literal value or contains dynamic placeholder variables.</p> <dl> <dt>DYNAMIC</dt> <dd> <p>The endpoint URL contains RFC 6570 placeholders that the service resolves at fulfillment time.</p> </dd> <dt>STATIC</dt> <dd> <p>The endpoint URL is a literal URL used directly.</p> </dd> </dl>"""
ApiEndpointType: TypeAlias = Literal[
    "STATIC",
    "DYNAMIC",
]


# --- restJson1 ser/de ---
def serialize_json(value: ApiEndpointType) -> str:
    return value


def deserialize_json(data: str) -> ApiEndpointType:
    return cast(ApiEndpointType, data)
