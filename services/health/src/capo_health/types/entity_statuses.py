"""Generated from Smithy shape ``com.amazonaws.health#entityStatuses``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_health.types.count
    import capo_health.types.entity_status_code

entityStatuses: TypeAlias = dict[
    "capo_health.types.entity_status_code.entityStatusCode",
    "capo_health.types.count.count",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> entityStatuses:
    out: entityStatuses = {}
    for key, value in data.items():
        import capo_health.types.entity_status_code

        if value is None:
            continue
        out[capo_health.types.entity_status_code._deserialize_aws_json_1_1(key)] = value
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> entityStatuses:
    out: entityStatuses = {}
    for key, value in data.items():
        import capo_health.types.entity_status_code

        if value is None:
            continue
        out[capo_health.types.entity_status_code._deserialize_cbor(key)] = value
    return out
