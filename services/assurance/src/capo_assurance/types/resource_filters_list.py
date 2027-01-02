"""Generated from Smithy shape ``com.amazonaws.assurance#ResourceFiltersList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.resource_filter

ResourceFiltersList: TypeAlias = list[
    "capo_assurance.types.resource_filter.ResourceFilter"
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ResourceFiltersList) -> list:
    return list(value)


def _deserialize_cbor(data: list) -> ResourceFiltersList:
    return [item for item in data if item is not None]
