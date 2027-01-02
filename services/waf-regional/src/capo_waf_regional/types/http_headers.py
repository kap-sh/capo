"""Generated from Smithy shape ``com.amazonaws.wafregional#HTTPHeaders``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_waf_regional.types.http_header

HTTPHeaders: TypeAlias = list["capo_waf_regional.types.http_header.HTTPHeader"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> HTTPHeaders:
    import capo_waf_regional.types.http_header

    out: HTTPHeaders = []
    for item in data:
        if item is None:
            continue
        out.append(capo_waf_regional.types.http_header._deserialize_aws_json_1_1(item))
    return out
