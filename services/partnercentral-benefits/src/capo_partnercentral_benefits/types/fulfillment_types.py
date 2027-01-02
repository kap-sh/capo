"""Generated from Smithy shape ``com.amazonaws.partnercentralbenefits#FulfillmentTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_benefits.types.fulfillment_type

FulfillmentTypes: TypeAlias = list[
    "capo_partnercentral_benefits.types.fulfillment_type.FulfillmentType"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: FulfillmentTypes) -> list:
    import capo_partnercentral_benefits.types.fulfillment_type

    out: list = []
    for item in value:
        out.append(
            capo_partnercentral_benefits.types.fulfillment_type._serialize_aws_json_1_0(
                item
            )
        )
    return out


def _deserialize_aws_json_1_0(data: list) -> FulfillmentTypes:
    import capo_partnercentral_benefits.types.fulfillment_type

    out: FulfillmentTypes = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_benefits.types.fulfillment_type._deserialize_aws_json_1_0(
                item
            )
        )
    return out
