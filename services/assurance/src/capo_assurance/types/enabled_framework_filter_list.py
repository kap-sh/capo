"""Generated from Smithy shape ``com.amazonaws.assurance#EnabledFrameworkFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.enabled_framework_filter

EnabledFrameworkFilterList: TypeAlias = list[
    "capo_assurance.types.enabled_framework_filter.EnabledFrameworkFilter"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: EnabledFrameworkFilterList) -> list:
    import capo_assurance.types.enabled_framework_filter

    out: list = []
    for item in value:
        out.append(capo_assurance.types.enabled_framework_filter.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> EnabledFrameworkFilterList:
    import capo_assurance.types.enabled_framework_filter

    out: EnabledFrameworkFilterList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_assurance.types.enabled_framework_filter.deserialize_cbor(item))
    return out
