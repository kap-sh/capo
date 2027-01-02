"""Generated from Smithy shape ``com.amazonaws.osis#PipelineEndpointConnection``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_osis.types.aws_account_id
    import capo_osis.types.pipeline_arn
    import capo_osis.types.pipeline_endpoint_id
    import capo_osis.types.pipeline_endpoint_status


class PipelineEndpointConnection(TypedDict, closed=True):
    pipeline_arn: NotRequired["capo_osis.types.pipeline_arn.PipelineArn"]
    """<p>The Amazon Resource Name (ARN) of the pipeline in the endpoint connection.</p>"""
    endpoint_id: NotRequired["capo_osis.types.pipeline_endpoint_id.PipelineEndpointId"]
    """<p>The unique identifier of the endpoint in the connection.</p>"""
    status: NotRequired[
        "capo_osis.types.pipeline_endpoint_status.PipelineEndpointStatus"
    ]
    """<p>The current status of the pipeline endpoint connection.</p>"""
    vpc_endpoint_owner: NotRequired["capo_osis.types.aws_account_id.AwsAccountId"]
    """<p>The Amazon Web Services account ID that owns the VPC endpoint used in this connection.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PipelineEndpointConnection:
    out: PipelineEndpointConnection = {}  # type: ignore[typeddict-item]
    if data.get("PipelineArn") is not None:
        out["pipeline_arn"] = data["PipelineArn"]
    if data.get("EndpointId") is not None:
        out["endpoint_id"] = data["EndpointId"]
    if data.get("Status") is not None:
        import capo_osis.types.pipeline_endpoint_status

        out["status"] = capo_osis.types.pipeline_endpoint_status._deserialize_json(
            data["Status"]
        )
    if data.get("VpcEndpointOwner") is not None:
        out["vpc_endpoint_owner"] = data["VpcEndpointOwner"]
    return out
