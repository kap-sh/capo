"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#SalesActivities``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.sales_activity

SalesActivities: TypeAlias = list[
    "capo_partnercentral_selling.types.sales_activity.SalesActivity"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: SalesActivities) -> list:
    import capo_partnercentral_selling.types.sales_activity

    out: list = []
    for item in value:
        out.append(
            capo_partnercentral_selling.types.sales_activity._serialize_aws_json_1_0(
                item
            )
        )
    return out


def _deserialize_aws_json_1_0(data: list) -> SalesActivities:
    import capo_partnercentral_selling.types.sales_activity

    out: SalesActivities = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_selling.types.sales_activity._deserialize_aws_json_1_0(
                item
            )
        )
    return out
