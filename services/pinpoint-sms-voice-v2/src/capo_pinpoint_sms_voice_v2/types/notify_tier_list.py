"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#NotifyTierList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.notify_configuration_tier

NotifyTierList: TypeAlias = list[
    "capo_pinpoint_sms_voice_v2.types.notify_configuration_tier.NotifyConfigurationTier"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> NotifyTierList:
    return [item for item in data if item is not None]
