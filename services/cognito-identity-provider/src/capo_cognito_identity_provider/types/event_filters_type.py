"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#EventFiltersType``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.event_filter_type

EventFiltersType: TypeAlias = list[
    "capo_cognito_identity_provider.types.event_filter_type.EventFilterType"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: EventFiltersType) -> list:
    import capo_cognito_identity_provider.types.event_filter_type

    out: list = []
    for item in value:
        out.append(
            capo_cognito_identity_provider.types.event_filter_type._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> EventFiltersType:
    import capo_cognito_identity_provider.types.event_filter_type

    out: EventFiltersType = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cognito_identity_provider.types.event_filter_type._deserialize_aws_json_1_1(
                item
            )
        )
    return out
