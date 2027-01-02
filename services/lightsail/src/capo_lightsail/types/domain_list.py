"""Generated from Smithy shape ``com.amazonaws.lightsail#DomainList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.domain

DomainList: TypeAlias = list["capo_lightsail.types.domain.Domain"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DomainList:
    import capo_lightsail.types.domain

    out: DomainList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lightsail.types.domain._deserialize_aws_json_1_1(item))
    return out
