"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#AggregatableFieldList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.aggregatable_field

AggregatableFieldList: TypeAlias = list[
    "capo_partnercentral_selling.types.aggregatable_field.AggregatableField"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: AggregatableFieldList) -> list:
    import capo_partnercentral_selling.types.aggregatable_field

    out: list = []
    for item in value:
        out.append(
            capo_partnercentral_selling.types.aggregatable_field._serialize_aws_json_1_0(
                item
            )
        )
    return out


def _deserialize_aws_json_1_0(data: list) -> AggregatableFieldList:
    import capo_partnercentral_selling.types.aggregatable_field

    out: AggregatableFieldList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_selling.types.aggregatable_field._deserialize_aws_json_1_0(
                item
            )
        )
    return out
