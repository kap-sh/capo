"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsS3BucketNotificationConfigurationEvents``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string

AwsS3BucketNotificationConfigurationEvents: TypeAlias = list[
    "capo_securityhub.types.non_empty_string.NonEmptyString"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AwsS3BucketNotificationConfigurationEvents) -> list:
    return list(value)


def _deserialize_json(data: list) -> AwsS3BucketNotificationConfigurationEvents:
    return [item for item in data if item is not None]
