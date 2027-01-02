"""Generated from Smithy shape ``com.amazonaws.securityagent#ThreatModelList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_securityagent.types.threat_model

ThreatModelList: TypeAlias = list["capo_securityagent.types.threat_model.ThreatModel"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ThreatModelList:
    import capo_securityagent.types.threat_model

    out: ThreatModelList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityagent.types.threat_model._deserialize_json(item))
    return out


def _redact_sensitive(value: ThreatModelList) -> list[Any]:
    import capo_securityagent.types.threat_model

    return [
        capo_securityagent.types.threat_model._redact_sensitive(item) for item in value
    ]
