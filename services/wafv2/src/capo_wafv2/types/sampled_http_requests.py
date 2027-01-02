"""Generated from Smithy shape ``com.amazonaws.wafv2#SampledHTTPRequests``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wafv2.types.sampled_http_request

SampledHTTPRequests: TypeAlias = list[
    "capo_wafv2.types.sampled_http_request.SampledHTTPRequest"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SampledHTTPRequests:
    import capo_wafv2.types.sampled_http_request

    out: SampledHTTPRequests = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_wafv2.types.sampled_http_request._deserialize_aws_json_1_1(item)
        )
    return out
