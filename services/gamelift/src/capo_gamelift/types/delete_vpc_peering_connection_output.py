"""Generated from Smithy shape ``com.amazonaws.gamelift#DeleteVpcPeeringConnectionOutput``."""

from typing_extensions import TypedDict


class DeleteVpcPeeringConnectionOutput(TypedDict, closed=True):
    pass


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteVpcPeeringConnectionOutput:
    out: DeleteVpcPeeringConnectionOutput = {}  # type: ignore[typeddict-item]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DeleteVpcPeeringConnectionOutput:
    out: DeleteVpcPeeringConnectionOutput = {}  # type: ignore[typeddict-item]
    return out
