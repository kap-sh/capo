"""Generated from Smithy shape ``com.amazonaws.storagegateway#ListVolumeRecoveryPointsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_storage_gateway.types.gateway_arn
    import capo_storage_gateway.types.volume_recovery_point_infos


class ListVolumeRecoveryPointsOutput(TypedDict, closed=True):
    gateway_arn: NotRequired["capo_storage_gateway.types.gateway_arn.GatewayARN"]
    volume_recovery_point_infos: NotRequired[
        "capo_storage_gateway.types.volume_recovery_point_infos.VolumeRecoveryPointInfos"
    ]
    """<p>An array of <a>VolumeRecoveryPointInfo</a> objects.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListVolumeRecoveryPointsOutput:
    out: ListVolumeRecoveryPointsOutput = {}  # type: ignore[typeddict-item]
    if data.get("GatewayARN") is not None:
        out["gateway_arn"] = data["GatewayARN"]
    if data.get("VolumeRecoveryPointInfos") is not None:
        import capo_storage_gateway.types.volume_recovery_point_infos

        out["volume_recovery_point_infos"] = (
            capo_storage_gateway.types.volume_recovery_point_infos._deserialize_aws_json_1_1(
                data["VolumeRecoveryPointInfos"]
            )
        )
    return out
