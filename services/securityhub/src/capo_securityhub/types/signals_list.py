"""Generated from Smithy shape ``com.amazonaws.securityhub#SignalsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.signal

SignalsList: TypeAlias = list["capo_securityhub.types.signal.Signal"]


# --- restJson1 ser/de ---
def _serialize_json(value: SignalsList) -> list:
    import capo_securityhub.types.signal

    out: list = []
    for item in value:
        out.append(capo_securityhub.types.signal._serialize_json(item))
    return out


def _deserialize_json(data: list) -> SignalsList:
    import capo_securityhub.types.signal

    out: SignalsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityhub.types.signal._deserialize_json(item))
    return out
