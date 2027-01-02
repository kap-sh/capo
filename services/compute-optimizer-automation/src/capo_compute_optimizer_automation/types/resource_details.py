"""Generated from Smithy shape ``com.amazonaws.computeoptimizerautomation#ResourceDetails``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_compute_optimizer_automation.errors import (
    DeserializationError,
)
from capo_compute_optimizer_automation.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_compute_optimizer_automation.types.ebs_volume


class ResourceDetailsEbsVolumeMember(TypedDict, closed=True):
    ebsVolume: "capo_compute_optimizer_automation.types.ebs_volume.EbsVolume"


ResourceDetails: TypeAlias = ResourceDetailsEbsVolumeMember | UnknownUnionMember


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ResourceDetails:
    if data.get("ebsVolume") is not None:
        import capo_compute_optimizer_automation.types.ebs_volume

        return {
            "ebsVolume": capo_compute_optimizer_automation.types.ebs_volume._deserialize_aws_json_1_0(
                data["ebsVolume"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("ResourceDetails: no recognized variant key")


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ResourceDetails:
    if data.get("ebsVolume") is not None:
        import capo_compute_optimizer_automation.types.ebs_volume

        return {
            "ebsVolume": capo_compute_optimizer_automation.types.ebs_volume._deserialize_cbor(
                data["ebsVolume"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("ResourceDetails: no recognized variant key")
