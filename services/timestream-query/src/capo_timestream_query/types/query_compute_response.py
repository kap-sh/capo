"""Generated from Smithy shape ``com.amazonaws.timestreamquery#QueryComputeResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_timestream_query.types.compute_mode
    import capo_timestream_query.types.provisioned_capacity_response


class QueryComputeResponse(TypedDict, closed=True):
    compute_mode: NotRequired["capo_timestream_query.types.compute_mode.ComputeMode"]
    """<p>The mode in which Timestream Compute Units (TCUs) are allocated and utilized within an account. Note that in the Asia Pacific (Mumbai) region, the API operation only recognizes the value <code>PROVISIONED</code>.</p>"""
    provisioned_capacity: NotRequired[
        "capo_timestream_query.types.provisioned_capacity_response.ProvisionedCapacityResponse"
    ]
    """<p>Configuration object that contains settings for provisioned Timestream Compute Units (TCUs) in your account.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> QueryComputeResponse:
    out: QueryComputeResponse = {}  # type: ignore[typeddict-item]
    if data.get("ComputeMode") is not None:
        import capo_timestream_query.types.compute_mode

        out["compute_mode"] = (
            capo_timestream_query.types.compute_mode._deserialize_aws_json_1_0(
                data["ComputeMode"]
            )
        )
    if data.get("ProvisionedCapacity") is not None:
        import capo_timestream_query.types.provisioned_capacity_response

        out["provisioned_capacity"] = (
            capo_timestream_query.types.provisioned_capacity_response._deserialize_aws_json_1_0(
                data["ProvisionedCapacity"]
            )
        )
    return out
