"""Generated from Smithy shape ``com.amazonaws.wafv2#ManagedProductDescriptors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wafv2.types.managed_product_descriptor

ManagedProductDescriptors: TypeAlias = list[
    "capo_wafv2.types.managed_product_descriptor.ManagedProductDescriptor"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ManagedProductDescriptors:
    import capo_wafv2.types.managed_product_descriptor

    out: ManagedProductDescriptors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_wafv2.types.managed_product_descriptor._deserialize_aws_json_1_1(item)
        )
    return out
