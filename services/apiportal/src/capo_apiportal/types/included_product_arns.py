"""Generated from Smithy shape ``com.amazonaws.apiportal#IncludedProductArns``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_apiportal.types.product_arn

IncludedProductArns: TypeAlias = list["capo_apiportal.types.product_arn.ProductArn"]


# --- restJson1 ser/de ---
def _serialize_json(value: IncludedProductArns) -> list:
    return list(value)


def _deserialize_json(data: list) -> IncludedProductArns:
    return [item for item in data if item is not None]
