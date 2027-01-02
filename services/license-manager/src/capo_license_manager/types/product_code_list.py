"""Generated from Smithy shape ``com.amazonaws.licensemanager#ProductCodeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_license_manager.types.product_code_list_item

ProductCodeList: TypeAlias = list[
    "capo_license_manager.types.product_code_list_item.ProductCodeListItem"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ProductCodeList) -> list:
    import capo_license_manager.types.product_code_list_item

    out: list = []
    for item in value:
        out.append(
            capo_license_manager.types.product_code_list_item._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> ProductCodeList:
    import capo_license_manager.types.product_code_list_item

    out: ProductCodeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_license_manager.types.product_code_list_item._deserialize_aws_json_1_1(
                item
            )
        )
    return out
