"""Generated from Smithy shape ``com.amazonaws.securityhub#SoftwareList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.software_result

SoftwareList: TypeAlias = list["capo_securityhub.types.software_result.SoftwareResult"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SoftwareList:
    import capo_securityhub.types.software_result

    out: SoftwareList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityhub.types.software_result._deserialize_json(item))
    return out
