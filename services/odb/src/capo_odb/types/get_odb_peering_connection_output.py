"""Generated from Smithy shape ``com.amazonaws.odb#GetOdbPeeringConnectionOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_odb.types.odb_peering_connection


class GetOdbPeeringConnectionOutput(TypedDict, closed=True):
    odb_peering_connection: NotRequired[
        "capo_odb.types.odb_peering_connection.OdbPeeringConnection"
    ]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> GetOdbPeeringConnectionOutput:
    out: GetOdbPeeringConnectionOutput = {}  # type: ignore[typeddict-item]
    if data.get("odbPeeringConnection") is not None:
        import capo_odb.types.odb_peering_connection

        out["odb_peering_connection"] = (
            capo_odb.types.odb_peering_connection._deserialize_aws_json_1_0(
                data["odbPeeringConnection"]
            )
        )
    return out
