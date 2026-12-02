"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#SpaceDataAccessRoleManagedPolicyList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.space_data_access_role_managed_policy

SpaceDataAccessRoleManagedPolicyList: TypeAlias = list[
    "capo_cloudwatchomni.types.space_data_access_role_managed_policy.SpaceDataAccessRoleManagedPolicy"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: SpaceDataAccessRoleManagedPolicyList) -> list:
    import capo_cloudwatchomni.types.space_data_access_role_managed_policy

    out: list = []
    for item in value:
        out.append(
            capo_cloudwatchomni.types.space_data_access_role_managed_policy.serialize_cbor(
                item
            )
        )
    return out


def deserialize_cbor(data: list) -> SpaceDataAccessRoleManagedPolicyList:
    import capo_cloudwatchomni.types.space_data_access_role_managed_policy

    out: SpaceDataAccessRoleManagedPolicyList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudwatchomni.types.space_data_access_role_managed_policy.deserialize_cbor(
                item
            )
        )
    return out
