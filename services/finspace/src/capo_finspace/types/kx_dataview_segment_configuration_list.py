"""Generated from Smithy shape ``com.amazonaws.finspace#KxDataviewSegmentConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_finspace.types.kx_dataview_segment_configuration

KxDataviewSegmentConfigurationList: TypeAlias = list[
    "capo_finspace.types.kx_dataview_segment_configuration.KxDataviewSegmentConfiguration"
]


# --- restJson1 ser/de ---
def _serialize_json(value: KxDataviewSegmentConfigurationList) -> list:
    import capo_finspace.types.kx_dataview_segment_configuration

    out: list = []
    for item in value:
        out.append(
            capo_finspace.types.kx_dataview_segment_configuration._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> KxDataviewSegmentConfigurationList:
    import capo_finspace.types.kx_dataview_segment_configuration

    out: KxDataviewSegmentConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_finspace.types.kx_dataview_segment_configuration._deserialize_json(
                item
            )
        )
    return out
