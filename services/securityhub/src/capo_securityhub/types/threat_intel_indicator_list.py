"""Generated from Smithy shape ``com.amazonaws.securityhub#ThreatIntelIndicatorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.threat_intel_indicator

ThreatIntelIndicatorList: TypeAlias = list[
    "capo_securityhub.types.threat_intel_indicator.ThreatIntelIndicator"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ThreatIntelIndicatorList) -> list:
    import capo_securityhub.types.threat_intel_indicator

    out: list = []
    for item in value:
        out.append(capo_securityhub.types.threat_intel_indicator._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ThreatIntelIndicatorList:
    import capo_securityhub.types.threat_intel_indicator

    out: ThreatIntelIndicatorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.threat_intel_indicator._deserialize_json(item)
        )
    return out
