"""Generated from Smithy shape ``com.amazonaws.kafka#DeleteVpcConnectionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__string
    import capo_kafka.types.vpc_connection_state


class DeleteVpcConnectionResponse(TypedDict, closed=True):
    vpc_connection_arn: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The Amazon Resource Name (ARN) that uniquely identifies an MSK VPC connection.</p>"""
    state: NotRequired["capo_kafka.types.vpc_connection_state.VpcConnectionState"]
    """<p>The state of the VPC connection.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteVpcConnectionResponse:
    out: DeleteVpcConnectionResponse = {}  # type: ignore[typeddict-item]
    if data.get("vpcConnectionArn") is not None:
        out["vpc_connection_arn"] = data["vpcConnectionArn"]
    if data.get("state") is not None:
        import capo_kafka.types.vpc_connection_state

        out["state"] = capo_kafka.types.vpc_connection_state._deserialize_json(
            data["state"]
        )
    return out
