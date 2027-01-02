"""Generated from Smithy shape ``com.amazonaws.wafv2#CustomHTTPHeaders``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wafv2.types.custom_http_header

CustomHTTPHeaders: TypeAlias = list[
    "capo_wafv2.types.custom_http_header.CustomHTTPHeader"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CustomHTTPHeaders) -> list:
    import capo_wafv2.types.custom_http_header

    out: list = []
    for item in value:
        out.append(capo_wafv2.types.custom_http_header._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> CustomHTTPHeaders:
    import capo_wafv2.types.custom_http_header

    out: CustomHTTPHeaders = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wafv2.types.custom_http_header._deserialize_aws_json_1_1(item))
    return out
