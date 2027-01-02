"""Generated from Smithy shape ``com.amazonaws.synthetics#RuntimeVersionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_synthetics.types.runtime_version

RuntimeVersionList: TypeAlias = list[
    "capo_synthetics.types.runtime_version.RuntimeVersion"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RuntimeVersionList:
    import capo_synthetics.types.runtime_version

    out: RuntimeVersionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_synthetics.types.runtime_version._deserialize_json(item))
    return out
