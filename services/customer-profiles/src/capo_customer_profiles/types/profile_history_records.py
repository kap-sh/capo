"""Generated from Smithy shape ``com.amazonaws.customerprofiles#ProfileHistoryRecords``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_customer_profiles.types.profile_history_record

ProfileHistoryRecords: TypeAlias = list[
    "capo_customer_profiles.types.profile_history_record.ProfileHistoryRecord"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ProfileHistoryRecords:
    import capo_customer_profiles.types.profile_history_record

    out: ProfileHistoryRecords = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_customer_profiles.types.profile_history_record._deserialize_json(item)
        )
    return out
