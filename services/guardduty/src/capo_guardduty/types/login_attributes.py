"""Generated from Smithy shape ``com.amazonaws.guardduty#LoginAttributes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.login_attribute

LoginAttributes: TypeAlias = list["capo_guardduty.types.login_attribute.LoginAttribute"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> LoginAttributes:
    import capo_guardduty.types.login_attribute

    out: LoginAttributes = []
    for item in data:
        if item is None:
            continue
        out.append(capo_guardduty.types.login_attribute._deserialize_json(item))
    return out
