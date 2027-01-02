"""Generated from Smithy shape ``com.amazonaws.securityhub#OcsfMapFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.ocsf_map_filter

OcsfMapFilterList: TypeAlias = list[
    "capo_securityhub.types.ocsf_map_filter.OcsfMapFilter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: OcsfMapFilterList) -> list:
    import capo_securityhub.types.ocsf_map_filter

    out: list = []
    for item in value:
        out.append(capo_securityhub.types.ocsf_map_filter._serialize_json(item))
    return out


def _deserialize_json(data: list) -> OcsfMapFilterList:
    import capo_securityhub.types.ocsf_map_filter

    out: OcsfMapFilterList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityhub.types.ocsf_map_filter._deserialize_json(item))
    return out
