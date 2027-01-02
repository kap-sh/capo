"""Generated from Smithy shape ``com.amazonaws.health#ServiceLifecycleList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_health.types.service_lifecycle

ServiceLifecycleList: TypeAlias = list[
    "capo_health.types.service_lifecycle.ServiceLifecycle"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ServiceLifecycleList:
    import capo_health.types.service_lifecycle

    out: ServiceLifecycleList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_health.types.service_lifecycle._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ServiceLifecycleList:
    import capo_health.types.service_lifecycle

    out: ServiceLifecycleList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_health.types.service_lifecycle._deserialize_cbor(item))
    return out
