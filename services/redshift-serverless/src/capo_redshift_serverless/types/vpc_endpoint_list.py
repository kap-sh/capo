"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#VpcEndpointList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_redshift_serverless.types.vpc_endpoint

VpcEndpointList: TypeAlias = list[
    "capo_redshift_serverless.types.vpc_endpoint.VpcEndpoint"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> VpcEndpointList:
    import capo_redshift_serverless.types.vpc_endpoint

    out: VpcEndpointList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_redshift_serverless.types.vpc_endpoint._deserialize_aws_json_1_1(item)
        )
    return out
