"""Generated from Smithy shape ``com.amazonaws.omics#VersionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_omics.types.version_name

VersionList: TypeAlias = list["capo_omics.types.version_name.VersionName"]


# --- restJson1 ser/de ---
def _serialize_json(value: VersionList) -> list:
    return list(value)
