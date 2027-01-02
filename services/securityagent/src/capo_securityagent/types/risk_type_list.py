"""Generated from Smithy shape ``com.amazonaws.securityagent#RiskTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityagent.types.risk_type

RiskTypeList: TypeAlias = list["capo_securityagent.types.risk_type.RiskType"]


# --- restJson1 ser/de ---
def _serialize_json(value: RiskTypeList) -> list:
    import capo_securityagent.types.risk_type

    out: list = []
    for item in value:
        out.append(capo_securityagent.types.risk_type._serialize_json(item))
    return out


def _deserialize_json(data: list) -> RiskTypeList:
    import capo_securityagent.types.risk_type

    out: RiskTypeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityagent.types.risk_type._deserialize_json(item))
    return out
