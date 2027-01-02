"""Generated from Smithy shape ``com.amazonaws.pricing#ServiceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pricing.types.service

ServiceList: TypeAlias = list["capo_pricing.types.service.Service"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ServiceList:
    import capo_pricing.types.service

    out: ServiceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_pricing.types.service._deserialize_aws_json_1_1(item))
    return out
