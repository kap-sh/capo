"""Generated from Smithy shape ``com.amazonaws.licensemanager#ProductInformationFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_license_manager.types.product_information_filter

ProductInformationFilterList: TypeAlias = list[
    "capo_license_manager.types.product_information_filter.ProductInformationFilter"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ProductInformationFilterList) -> list:
    import capo_license_manager.types.product_information_filter

    out: list = []
    for item in value:
        out.append(
            capo_license_manager.types.product_information_filter._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> ProductInformationFilterList:
    import capo_license_manager.types.product_information_filter

    out: ProductInformationFilterList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_license_manager.types.product_information_filter._deserialize_aws_json_1_1(
                item
            )
        )
    return out
