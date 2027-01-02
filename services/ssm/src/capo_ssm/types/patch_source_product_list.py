"""Generated from Smithy shape ``com.amazonaws.ssm#PatchSourceProductList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.patch_source_product

PatchSourceProductList: TypeAlias = list[
    "capo_ssm.types.patch_source_product.PatchSourceProduct"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PatchSourceProductList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> PatchSourceProductList:
    return [item for item in data if item is not None]
