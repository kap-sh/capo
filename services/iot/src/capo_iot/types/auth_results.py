"""Generated from Smithy shape ``com.amazonaws.iot#AuthResults``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.auth_result

AuthResults: TypeAlias = list["capo_iot.types.auth_result.AuthResult"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AuthResults:
    import capo_iot.types.auth_result

    out: AuthResults = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot.types.auth_result._deserialize_json(item))
    return out
