"""Generated from Smithy shape ``com.amazonaws.configservice#PutAggregationAuthorizationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.aggregation_authorization


class PutAggregationAuthorizationResponse(TypedDict, closed=True):
    aggregation_authorization: NotRequired[
        "capo_config_service.types.aggregation_authorization.AggregationAuthorization"
    ]
    """<p>Returns an AggregationAuthorization object. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PutAggregationAuthorizationResponse:
    out: PutAggregationAuthorizationResponse = {}  # type: ignore[typeddict-item]
    if data.get("AggregationAuthorization") is not None:
        import capo_config_service.types.aggregation_authorization

        out["aggregation_authorization"] = (
            capo_config_service.types.aggregation_authorization._deserialize_aws_json_1_1(
                data["AggregationAuthorization"]
            )
        )
    return out
