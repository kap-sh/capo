"""Generated from Smithy shape ``com.amazonaws.osis#CreatePipelineEndpointRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_osis.types.pipeline_arn
    import capo_osis.types.pipeline_endpoint_vpc_options


class CreatePipelineEndpointRequest(TypedDict, closed=True):
    pipeline_arn: "capo_osis.types.pipeline_arn.PipelineArn"
    """<p>The Amazon Resource Name (ARN) of the pipeline to create the endpoint for.</p>"""
    vpc_options: (
        "capo_osis.types.pipeline_endpoint_vpc_options.PipelineEndpointVpcOptions"
    )
    """<p>Container for the VPC configuration for the pipeline endpoint, including subnet IDs and security group IDs.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreatePipelineEndpointRequest) -> dict:
    out: dict = {}
    out["PipelineArn"] = value["pipeline_arn"]
    import capo_osis.types.pipeline_endpoint_vpc_options

    out["VpcOptions"] = capo_osis.types.pipeline_endpoint_vpc_options._serialize_json(
        value["vpc_options"]
    )
    return out
