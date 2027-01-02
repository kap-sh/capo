"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsWafv2InsertHeadersList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.aws_wafv2_custom_http_header

AwsWafv2InsertHeadersList: TypeAlias = list[
    "capo_securityhub.types.aws_wafv2_custom_http_header.AwsWafv2CustomHttpHeader"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AwsWafv2InsertHeadersList) -> list:
    import capo_securityhub.types.aws_wafv2_custom_http_header

    out: list = []
    for item in value:
        out.append(
            capo_securityhub.types.aws_wafv2_custom_http_header._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> AwsWafv2InsertHeadersList:
    import capo_securityhub.types.aws_wafv2_custom_http_header

    out: AwsWafv2InsertHeadersList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.aws_wafv2_custom_http_header._deserialize_json(item)
        )
    return out
