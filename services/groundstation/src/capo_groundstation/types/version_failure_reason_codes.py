"""Generated from Smithy shape ``com.amazonaws.groundstation#VersionFailureReasonCodes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_groundstation.types.version_failure_reason_code

VersionFailureReasonCodes: TypeAlias = list[
    "capo_groundstation.types.version_failure_reason_code.VersionFailureReasonCode"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> VersionFailureReasonCodes:
    import capo_groundstation.types.version_failure_reason_code

    out: VersionFailureReasonCodes = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_groundstation.types.version_failure_reason_code._deserialize_json(item)
        )
    return out
