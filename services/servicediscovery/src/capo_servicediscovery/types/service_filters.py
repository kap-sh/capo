"""Generated from Smithy shape ``com.amazonaws.servicediscovery#ServiceFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_servicediscovery.types.service_filter

ServiceFilters: TypeAlias = list[
    "capo_servicediscovery.types.service_filter.ServiceFilter"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ServiceFilters) -> list:
    import capo_servicediscovery.types.service_filter

    out: list = []
    for item in value:
        out.append(
            capo_servicediscovery.types.service_filter._serialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ServiceFilters) -> list:
    import capo_servicediscovery.types.service_filter

    out: list = []
    for item in value:
        out.append(capo_servicediscovery.types.service_filter._serialize_cbor(item))
    return out
