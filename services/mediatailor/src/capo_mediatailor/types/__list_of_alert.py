"""Generated from Smithy shape ``com.amazonaws.mediatailor#__listOfAlert``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediatailor.types.alert

__listOfAlert: TypeAlias = list["capo_mediatailor.types.alert.Alert"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfAlert:
    import capo_mediatailor.types.alert

    out: __listOfAlert = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mediatailor.types.alert._deserialize_json(item))
    return out
