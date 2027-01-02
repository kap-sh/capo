"""Generated from Smithy shape ``com.amazonaws.securityhub#ThreatList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.threat

ThreatList: TypeAlias = list["capo_securityhub.types.threat.Threat"]


# --- restJson1 ser/de ---
def _serialize_json(value: ThreatList) -> list:
    import capo_securityhub.types.threat

    out: list = []
    for item in value:
        out.append(capo_securityhub.types.threat._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ThreatList:
    import capo_securityhub.types.threat

    out: ThreatList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityhub.types.threat._deserialize_json(item))
    return out
