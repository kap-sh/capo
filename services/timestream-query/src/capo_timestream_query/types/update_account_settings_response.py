"""Generated from Smithy shape ``com.amazonaws.timestreamquery#UpdateAccountSettingsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_timestream_query.types.max_query_capacity
    import capo_timestream_query.types.query_compute_response
    import capo_timestream_query.types.query_pricing_model


class UpdateAccountSettingsResponse(TypedDict, closed=True):
    max_query_tcu: NotRequired[
        "capo_timestream_query.types.max_query_capacity.MaxQueryCapacity"
    ]
    """<p>The configured maximum number of compute units the service will use at any point in time to serve your queries.</p>"""
    query_pricing_model: NotRequired[
        "capo_timestream_query.types.query_pricing_model.QueryPricingModel"
    ]
    """<p>The pricing model for an account.</p>"""
    query_compute: NotRequired[
        "capo_timestream_query.types.query_compute_response.QueryComputeResponse"
    ]
    """<p>Confirms the updated account settings for querying data in your account.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> UpdateAccountSettingsResponse:
    out: UpdateAccountSettingsResponse = {}  # type: ignore[typeddict-item]
    if data.get("MaxQueryTCU") is not None:
        out["max_query_tcu"] = data["MaxQueryTCU"]
    if data.get("QueryPricingModel") is not None:
        import capo_timestream_query.types.query_pricing_model

        out["query_pricing_model"] = (
            capo_timestream_query.types.query_pricing_model._deserialize_aws_json_1_0(
                data["QueryPricingModel"]
            )
        )
    if data.get("QueryCompute") is not None:
        import capo_timestream_query.types.query_compute_response

        out["query_compute"] = (
            capo_timestream_query.types.query_compute_response._deserialize_aws_json_1_0(
                data["QueryCompute"]
            )
        )
    return out
