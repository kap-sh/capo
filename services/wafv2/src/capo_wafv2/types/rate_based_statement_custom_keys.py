"""Generated from Smithy shape ``com.amazonaws.wafv2#RateBasedStatementCustomKeys``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wafv2.types.rate_based_statement_custom_key

RateBasedStatementCustomKeys: TypeAlias = list[
    "capo_wafv2.types.rate_based_statement_custom_key.RateBasedStatementCustomKey"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RateBasedStatementCustomKeys) -> list:
    import capo_wafv2.types.rate_based_statement_custom_key

    out: list = []
    for item in value:
        out.append(
            capo_wafv2.types.rate_based_statement_custom_key._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> RateBasedStatementCustomKeys:
    import capo_wafv2.types.rate_based_statement_custom_key

    out: RateBasedStatementCustomKeys = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_wafv2.types.rate_based_statement_custom_key._deserialize_aws_json_1_1(
                item
            )
        )
    return out
