"""Generated from Smithy shape ``com.amazonaws.kendra#SalesforceChatterFeedIncludeFilterTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra.types.salesforce_chatter_feed_include_filter_type

SalesforceChatterFeedIncludeFilterTypes: TypeAlias = list[
    "capo_kendra.types.salesforce_chatter_feed_include_filter_type.SalesforceChatterFeedIncludeFilterType"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SalesforceChatterFeedIncludeFilterTypes) -> list:
    import capo_kendra.types.salesforce_chatter_feed_include_filter_type

    out: list = []
    for item in value:
        out.append(
            capo_kendra.types.salesforce_chatter_feed_include_filter_type._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> SalesforceChatterFeedIncludeFilterTypes:
    import capo_kendra.types.salesforce_chatter_feed_include_filter_type

    out: SalesforceChatterFeedIncludeFilterTypes = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_kendra.types.salesforce_chatter_feed_include_filter_type._deserialize_aws_json_1_1(
                item
            )
        )
    return out
