"""Generated from Smithy shape ``com.amazonaws.chimesdkmessaging#BatchCreateChannelMembershipErrors``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_chime_sdk_messaging.types.batch_create_channel_membership_error

BatchCreateChannelMembershipErrors: TypeAlias = list[
    "capo_chime_sdk_messaging.types.batch_create_channel_membership_error.BatchCreateChannelMembershipError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> BatchCreateChannelMembershipErrors:
    import capo_chime_sdk_messaging.types.batch_create_channel_membership_error

    out: BatchCreateChannelMembershipErrors = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_chime_sdk_messaging.types.batch_create_channel_membership_error._deserialize_json(
                item
            )
        )
    return out
