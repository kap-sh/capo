"""Generated from Smithy shape ``com.amazonaws.ssmincidents#ChatbotSnsConfigurationSet``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_incidents.types.sns_arn

ChatbotSnsConfigurationSet: TypeAlias = list["capo_ssm_incidents.types.sns_arn.SnsArn"]


# --- restJson1 ser/de ---
def _serialize_json(value: ChatbotSnsConfigurationSet) -> list:
    return list(value)


def _deserialize_json(data: list) -> ChatbotSnsConfigurationSet:
    return [item for item in data if item is not None]
