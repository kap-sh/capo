"""Generated from Smithy shape ``com.amazonaws.securityhub#StatusReasonsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.status_reason

StatusReasonsList: TypeAlias = list["capo_securityhub.types.status_reason.StatusReason"]


# --- restJson1 ser/de ---
def _serialize_json(value: StatusReasonsList) -> list:
    import capo_securityhub.types.status_reason

    out: list = []
    for item in value:
        out.append(capo_securityhub.types.status_reason._serialize_json(item))
    return out


def _deserialize_json(data: list) -> StatusReasonsList:
    import capo_securityhub.types.status_reason

    out: StatusReasonsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityhub.types.status_reason._deserialize_json(item))
    return out
