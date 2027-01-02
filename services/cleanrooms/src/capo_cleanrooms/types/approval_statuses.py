"""Generated from Smithy shape ``com.amazonaws.cleanrooms#ApprovalStatuses``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanrooms.types.account_id
    import capo_cleanrooms.types.approval_status_details

ApprovalStatuses: TypeAlias = dict[
    "capo_cleanrooms.types.account_id.AccountId",
    "capo_cleanrooms.types.approval_status_details.ApprovalStatusDetails",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ApprovalStatuses:
    out: ApprovalStatuses = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_cleanrooms.types.approval_status_details

        out[key] = capo_cleanrooms.types.approval_status_details._deserialize_json(
            value
        )
    return out
