"""Generated from Smithy shape ``com.amazonaws.configservice#RelatedEventList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.related_event

RelatedEventList: TypeAlias = list[
    "capo_config_service.types.related_event.RelatedEvent"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> RelatedEventList:
    return [item for item in data if item is not None]
