"""Generated from Smithy shape ``com.amazonaws.storagegateway#DescribeTapeRecoveryPointsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_storage_gateway.types.gateway_arn
    import capo_storage_gateway.types.marker
    import capo_storage_gateway.types.tape_recovery_point_infos


class DescribeTapeRecoveryPointsOutput(TypedDict, closed=True):
    gateway_arn: NotRequired["capo_storage_gateway.types.gateway_arn.GatewayARN"]
    tape_recovery_point_infos: NotRequired[
        "capo_storage_gateway.types.tape_recovery_point_infos.TapeRecoveryPointInfos"
    ]
    """<p>An array of TapeRecoveryPointInfos that are available for the specified gateway.</p>"""
    marker: NotRequired["capo_storage_gateway.types.marker.Marker"]
    """<p>An opaque string that indicates the position at which the virtual tape recovery points that were listed for description ended.</p> <p>Use this marker in your next request to list the next set of virtual tape recovery points in the list. If there are no more recovery points to describe, this field does not appear in the response.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeTapeRecoveryPointsOutput:
    out: DescribeTapeRecoveryPointsOutput = {}  # type: ignore[typeddict-item]
    if data.get("GatewayARN") is not None:
        out["gateway_arn"] = data["GatewayARN"]
    if data.get("TapeRecoveryPointInfos") is not None:
        import capo_storage_gateway.types.tape_recovery_point_infos

        out["tape_recovery_point_infos"] = (
            capo_storage_gateway.types.tape_recovery_point_infos._deserialize_aws_json_1_1(
                data["TapeRecoveryPointInfos"]
            )
        )
    if data.get("Marker") is not None:
        out["marker"] = data["Marker"]
    return out
