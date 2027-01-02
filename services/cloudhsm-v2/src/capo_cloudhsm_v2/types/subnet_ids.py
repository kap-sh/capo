"""Generated from Smithy shape ``com.amazonaws.cloudhsmv2#SubnetIds``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudhsm_v2.types.subnet_id

SubnetIds: TypeAlias = list["capo_cloudhsm_v2.types.subnet_id.SubnetId"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SubnetIds) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SubnetIds) -> list:
    return list(value)
