"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#EngagementSearchFilterValues``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.engagement_search_string_value

EngagementSearchFilterValues: TypeAlias = list[
    "capo_partnercentral_selling.types.engagement_search_string_value.EngagementSearchStringValue"
]


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: EngagementSearchFilterValues) -> list:
    return list(value)


def deserialize_aws_json_1_0(data: list) -> EngagementSearchFilterValues:
    return [item for item in data if item is not None]


def redact_sensitive(value: EngagementSearchFilterValues) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)
