"""Generated from Smithy shape ``com.amazonaws.appconfig#AppliedExtensions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appconfig.types.applied_extension

AppliedExtensions: TypeAlias = list[
    "capo_appconfig.types.applied_extension.AppliedExtension"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AppliedExtensions:
    import capo_appconfig.types.applied_extension

    out: AppliedExtensions = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appconfig.types.applied_extension._deserialize_json(item))
    return out
