"""Generated from Smithy shape ``com.amazonaws.directoryservicedata#UserSummaryList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_directory_service_data.types.user_summary

UserSummaryList: TypeAlias = list[
    "capo_directory_service_data.types.user_summary.UserSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> UserSummaryList:
    import capo_directory_service_data.types.user_summary

    out: UserSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_directory_service_data.types.user_summary._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: UserSummaryList) -> list[Any]:
    import capo_directory_service_data.types.user_summary

    return [
        capo_directory_service_data.types.user_summary._redact_sensitive(item)
        for item in value
    ]
