"""Generated from Smithy shape ``com.amazonaws.transfer#CustomHttpHeader``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_transfer.types.custom_http_header_key_type
    import capo_transfer.types.custom_http_header_value_type


class CustomHttpHeader(TypedDict, closed=True):
    key: NotRequired[
        "capo_transfer.types.custom_http_header_key_type.CustomHttpHeaderKeyType"
    ]
    """<p>The name of the custom HTTP header.</p>"""
    value: NotRequired[
        "capo_transfer.types.custom_http_header_value_type.CustomHttpHeaderValueType"
    ]
    """<p>The value of the custom HTTP header.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CustomHttpHeader) -> dict:
    out: dict = {}
    if "key" in value:
        out["Key"] = value["key"]
    if "value" in value:
        out["Value"] = value["value"]
    return out
