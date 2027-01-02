"""Generated from Smithy shape ``com.amazonaws.configservice#AggregationAuthorizationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.aggregation_authorization

AggregationAuthorizationList: TypeAlias = list[
    "capo_config_service.types.aggregation_authorization.AggregationAuthorization"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AggregationAuthorizationList:
    import capo_config_service.types.aggregation_authorization

    out: AggregationAuthorizationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_config_service.types.aggregation_authorization._deserialize_aws_json_1_1(
                item
            )
        )
    return out
