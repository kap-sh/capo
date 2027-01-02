"""Generated from Smithy shape ``com.amazonaws.securityhub#Standards``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.standard

Standards: TypeAlias = list["capo_securityhub.types.standard.Standard"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Standards:
    import capo_securityhub.types.standard

    out: Standards = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityhub.types.standard._deserialize_json(item))
    return out
