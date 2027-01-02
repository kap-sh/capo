"""Generated from Smithy shape ``com.amazonaws.odb#OdbPeeringConnectionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_odb.types.odb_peering_connection_summary

OdbPeeringConnectionList: TypeAlias = list[
    "capo_odb.types.odb_peering_connection_summary.OdbPeeringConnectionSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> OdbPeeringConnectionList:
    import capo_odb.types.odb_peering_connection_summary

    out: OdbPeeringConnectionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_odb.types.odb_peering_connection_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out
