"""Generated from Smithy shape ``com.amazonaws.inspector2#Vulnerabilities``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector2.types.vulnerability

Vulnerabilities: TypeAlias = list["capo_inspector2.types.vulnerability.Vulnerability"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Vulnerabilities:
    import capo_inspector2.types.vulnerability

    out: Vulnerabilities = []
    for item in data:
        if item is None:
            continue
        out.append(capo_inspector2.types.vulnerability._deserialize_json(item))
    return out
