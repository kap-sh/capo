"""Generated from Smithy shape ``com.amazonaws.chimesdkidentity#AppInstanceUserList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_chime_sdk_identity.types.app_instance_user_summary

AppInstanceUserList: TypeAlias = list[
    "capo_chime_sdk_identity.types.app_instance_user_summary.AppInstanceUserSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AppInstanceUserList:
    import capo_chime_sdk_identity.types.app_instance_user_summary

    out: AppInstanceUserList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_chime_sdk_identity.types.app_instance_user_summary._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: AppInstanceUserList) -> list[Any]:
    import capo_chime_sdk_identity.types.app_instance_user_summary

    return [
        capo_chime_sdk_identity.types.app_instance_user_summary._redact_sensitive(item)
        for item in value
    ]
