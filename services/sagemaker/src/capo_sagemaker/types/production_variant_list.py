"""Generated from Smithy shape ``com.amazonaws.sagemaker#ProductionVariantList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.production_variant

ProductionVariantList: TypeAlias = list[
    "capo_sagemaker.types.production_variant.ProductionVariant"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ProductionVariantList) -> list:
    import capo_sagemaker.types.production_variant

    out: list = []
    for item in value:
        out.append(
            capo_sagemaker.types.production_variant._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> ProductionVariantList:
    import capo_sagemaker.types.production_variant

    out: ProductionVariantList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.production_variant._deserialize_aws_json_1_1(item)
        )
    return out
