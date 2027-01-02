"""Generated from Smithy shape ``com.amazonaws.servicediscovery#InstanceIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_servicediscovery.types.resource_id

InstanceIdList: TypeAlias = list["capo_servicediscovery.types.resource_id.ResourceId"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InstanceIdList) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: InstanceIdList) -> list:
    return list(value)
