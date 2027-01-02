"""Generated from Smithy shape ``com.amazonaws.configservice#UnprocessedResourceIdentifierList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.aggregate_resource_identifier

UnprocessedResourceIdentifierList: TypeAlias = list[
    "capo_config_service.types.aggregate_resource_identifier.AggregateResourceIdentifier"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> UnprocessedResourceIdentifierList:
    import capo_config_service.types.aggregate_resource_identifier

    out: UnprocessedResourceIdentifierList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_config_service.types.aggregate_resource_identifier._deserialize_aws_json_1_1(
                item
            )
        )
    return out
