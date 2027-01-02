"""Generated from Smithy shape ``com.amazonaws.finspace#KxDataviewActiveVersionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_finspace.types.kx_dataview_active_version

KxDataviewActiveVersionList: TypeAlias = list[
    "capo_finspace.types.kx_dataview_active_version.KxDataviewActiveVersion"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> KxDataviewActiveVersionList:
    import capo_finspace.types.kx_dataview_active_version

    out: KxDataviewActiveVersionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_finspace.types.kx_dataview_active_version._deserialize_json(item)
        )
    return out
