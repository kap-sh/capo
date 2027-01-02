"""Generated from Smithy shape ``com.amazonaws.securityhub#CvssList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.cvss

CvssList: TypeAlias = list["capo_securityhub.types.cvss.Cvss"]


# --- restJson1 ser/de ---
def _serialize_json(value: CvssList) -> list:
    import capo_securityhub.types.cvss

    out: list = []
    for item in value:
        out.append(capo_securityhub.types.cvss._serialize_json(item))
    return out


def _deserialize_json(data: list) -> CvssList:
    import capo_securityhub.types.cvss

    out: CvssList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityhub.types.cvss._deserialize_json(item))
    return out
