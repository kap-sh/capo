"""Generated from Smithy shape ``com.amazonaws.apiportal#ProductPageArnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_apiportal.types.product_page_arn

ProductPageArnList: TypeAlias = list[
    "capo_apiportal.types.product_page_arn.ProductPageArn"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ProductPageArnList) -> list:
    return list(value)


def _deserialize_json(data: list) -> ProductPageArnList:
    return [item for item in data if item is not None]
