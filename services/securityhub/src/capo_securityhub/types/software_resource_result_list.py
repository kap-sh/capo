"""Generated from Smithy shape ``com.amazonaws.securityhub#SoftwareResourceResultList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.software_resource_result

SoftwareResourceResultList: TypeAlias = list[
    "capo_securityhub.types.software_resource_result.SoftwareResourceResult"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SoftwareResourceResultList:
    import capo_securityhub.types.software_resource_result

    out: SoftwareResourceResultList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.software_resource_result._deserialize_json(item)
        )
    return out
