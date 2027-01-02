"""Generated from Smithy shape ``com.amazonaws.qapps#AppRequiredCapabilities``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qapps.types.app_required_capability

AppRequiredCapabilities: TypeAlias = list[
    "capo_qapps.types.app_required_capability.AppRequiredCapability"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AppRequiredCapabilities:
    import capo_qapps.types.app_required_capability

    out: AppRequiredCapabilities = []
    for item in data:
        if item is None:
            continue
        out.append(capo_qapps.types.app_required_capability._deserialize_json(item))
    return out
