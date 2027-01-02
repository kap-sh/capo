"""Generated from Smithy shape ``com.amazonaws.osis#PipelineEndpoint``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_osis.types.pipeline_arn
    import capo_osis.types.pipeline_endpoint_id
    import capo_osis.types.pipeline_endpoint_status
    import capo_osis.types.pipeline_endpoint_vpc_options
    import capo_osis.types.string


class PipelineEndpoint(TypedDict, closed=True):
    pipeline_arn: NotRequired["capo_osis.types.pipeline_arn.PipelineArn"]
    """<p>The Amazon Resource Name (ARN) of the pipeline associated with this endpoint.</p>"""
    endpoint_id: NotRequired["capo_osis.types.pipeline_endpoint_id.PipelineEndpointId"]
    """<p>The unique identifier for the pipeline endpoint.</p>"""
    status: NotRequired[
        "capo_osis.types.pipeline_endpoint_status.PipelineEndpointStatus"
    ]
    """<p>The current status of the pipeline endpoint.</p>"""
    vpc_id: NotRequired["capo_osis.types.string.String"]
    """<p>The ID of the VPC where the pipeline endpoint is created.</p>"""
    vpc_options: NotRequired[
        "capo_osis.types.pipeline_endpoint_vpc_options.PipelineEndpointVpcOptions"
    ]
    """<p>Configuration options for the VPC endpoint, including subnet and security group settings.</p>"""
    ingest_endpoint_url: NotRequired["capo_osis.types.string.String"]
    """<p>The URL used to ingest data to the pipeline through the VPC endpoint.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PipelineEndpoint:
    out: PipelineEndpoint = {}  # type: ignore[typeddict-item]
    if data.get("PipelineArn") is not None:
        out["pipeline_arn"] = data["PipelineArn"]
    if data.get("EndpointId") is not None:
        out["endpoint_id"] = data["EndpointId"]
    if data.get("Status") is not None:
        import capo_osis.types.pipeline_endpoint_status

        out["status"] = capo_osis.types.pipeline_endpoint_status._deserialize_json(
            data["Status"]
        )
    if data.get("VpcId") is not None:
        out["vpc_id"] = data["VpcId"]
    if data.get("VpcOptions") is not None:
        import capo_osis.types.pipeline_endpoint_vpc_options

        out["vpc_options"] = (
            capo_osis.types.pipeline_endpoint_vpc_options._deserialize_json(
                data["VpcOptions"]
            )
        )
    if data.get("IngestEndpointUrl") is not None:
        out["ingest_endpoint_url"] = data["IngestEndpointUrl"]
    return out
