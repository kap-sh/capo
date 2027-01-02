"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#AwsProductsList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.aws_product_details

AwsProductsList: TypeAlias = list[
    "capo_partnercentral_selling.types.aws_product_details.AwsProductDetails"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> AwsProductsList:
    import capo_partnercentral_selling.types.aws_product_details

    out: AwsProductsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_partnercentral_selling.types.aws_product_details._deserialize_aws_json_1_0(
                item
            )
        )
    return out


def _redact_sensitive(value: AwsProductsList) -> list[Any]:
    import capo_partnercentral_selling.types.aws_product_details

    return [
        capo_partnercentral_selling.types.aws_product_details._redact_sensitive(item)
        for item in value
    ]
