"""Generated from Smithy shape ``com.amazonaws.guardduty#FilePaths``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_guardduty.types.scan_file_path

FilePaths: TypeAlias = list["capo_guardduty.types.scan_file_path.ScanFilePath"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FilePaths:
    import capo_guardduty.types.scan_file_path

    out: FilePaths = []
    for item in data:
        if item is None:
            continue
        out.append(capo_guardduty.types.scan_file_path._deserialize_json(item))
    return out
