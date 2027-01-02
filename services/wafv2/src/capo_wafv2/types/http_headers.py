"""Generated from Smithy shape ``com.amazonaws.wafv2#HTTPHeaders``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wafv2.types.http_header

HTTPHeaders: TypeAlias = list["capo_wafv2.types.http_header.HTTPHeader"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> HTTPHeaders:
    import capo_wafv2.types.http_header

    out: HTTPHeaders = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wafv2.types.http_header._deserialize_aws_json_1_1(item))
    return out
