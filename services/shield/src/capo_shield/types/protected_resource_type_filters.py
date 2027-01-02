"""Generated from Smithy shape ``com.amazonaws.shield#ProtectedResourceTypeFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_shield.types.protected_resource_type

ProtectedResourceTypeFilters: TypeAlias = list[
    "capo_shield.types.protected_resource_type.ProtectedResourceType"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ProtectedResourceTypeFilters) -> list:
    import capo_shield.types.protected_resource_type

    out: list = []
    for item in value:
        out.append(
            capo_shield.types.protected_resource_type._serialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ProtectedResourceTypeFilters) -> list:
    import capo_shield.types.protected_resource_type

    out: list = []
    for item in value:
        out.append(capo_shield.types.protected_resource_type._serialize_cbor(item))
    return out
