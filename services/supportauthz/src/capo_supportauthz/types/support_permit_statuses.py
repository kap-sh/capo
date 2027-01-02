"""Generated from Smithy shape ``com.amazonaws.supportauthz#SupportPermitStatuses``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_supportauthz.types.support_permit_status

SupportPermitStatuses: TypeAlias = list[
    "capo_supportauthz.types.support_permit_status.SupportPermitStatus"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SupportPermitStatuses) -> list:
    import capo_supportauthz.types.support_permit_status

    out: list = []
    for item in value:
        out.append(capo_supportauthz.types.support_permit_status._serialize_json(item))
    return out
