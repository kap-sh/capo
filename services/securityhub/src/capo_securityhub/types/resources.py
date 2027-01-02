"""Generated from Smithy shape ``com.amazonaws.securityhub#Resources``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.resource_result

Resources: TypeAlias = list["capo_securityhub.types.resource_result.ResourceResult"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Resources:
    import capo_securityhub.types.resource_result

    out: Resources = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityhub.types.resource_result._deserialize_json(item))
    return out
