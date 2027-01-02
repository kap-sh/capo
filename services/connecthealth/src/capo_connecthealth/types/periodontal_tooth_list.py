"""Generated from Smithy shape ``com.amazonaws.connecthealth#PeriodontalToothList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_connecthealth.types.periodontal_tooth

PeriodontalToothList: TypeAlias = list[
    "capo_connecthealth.types.periodontal_tooth.PeriodontalTooth"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PeriodontalToothList:
    import capo_connecthealth.types.periodontal_tooth

    out: PeriodontalToothList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connecthealth.types.periodontal_tooth._deserialize_json(item))
    return out


def _redact_sensitive(value: PeriodontalToothList) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)
