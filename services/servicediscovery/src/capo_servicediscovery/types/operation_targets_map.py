"""Generated from Smithy shape ``com.amazonaws.servicediscovery#OperationTargetsMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_servicediscovery.types.operation_target_type
    import capo_servicediscovery.types.resource_id

OperationTargetsMap: TypeAlias = dict[
    "capo_servicediscovery.types.operation_target_type.OperationTargetType",
    "capo_servicediscovery.types.resource_id.ResourceId",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> OperationTargetsMap:
    out: OperationTargetsMap = {}
    for key, value in data.items():
        import capo_servicediscovery.types.operation_target_type

        if value is None:
            continue
        out[
            capo_servicediscovery.types.operation_target_type._deserialize_aws_json_1_1(
                key
            )
        ] = value
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> OperationTargetsMap:
    out: OperationTargetsMap = {}
    for key, value in data.items():
        import capo_servicediscovery.types.operation_target_type

        if value is None:
            continue
        out[
            capo_servicediscovery.types.operation_target_type._deserialize_cbor(key)
        ] = value
    return out
