"""Generated from Smithy shape ``com.amazonaws.mpa#MfaMethods``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mpa.types.mfa_method

MfaMethods: TypeAlias = list["capo_mpa.types.mfa_method.MfaMethod"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MfaMethods:
    import capo_mpa.types.mfa_method

    out: MfaMethods = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mpa.types.mfa_method._deserialize_json(item))
    return out
