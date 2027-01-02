"""Generated from Smithy shape ``com.amazonaws.efs#FileSystemSize``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_efs.types.file_system_nullable_size_value
    import capo_efs.types.file_system_size_value
    import capo_efs.types.timestamp


class FileSystemSize(TypedDict, closed=True):
    value: "capo_efs.types.file_system_size_value.FileSystemSizeValue"
    """<p>The latest known metered size (in bytes) of data stored in the file system.</p>"""
    timestamp: NotRequired["capo_efs.types.timestamp.Timestamp"]
    """<p>The time at which the size of data, returned in the <code>Value</code> field, was determined. The value is the integer number of seconds since 1970-01-01T00:00:00Z.</p>"""
    value_in_ia: NotRequired[
        "capo_efs.types.file_system_nullable_size_value.FileSystemNullableSizeValue"
    ]
    """<p>The latest known metered size (in bytes) of data stored in the Infrequent Access storage class.</p>"""
    value_in_standard: NotRequired[
        "capo_efs.types.file_system_nullable_size_value.FileSystemNullableSizeValue"
    ]
    """<p>The latest known metered size (in bytes) of data stored in the Standard storage class.</p>"""
    value_in_archive: NotRequired[
        "capo_efs.types.file_system_nullable_size_value.FileSystemNullableSizeValue"
    ]
    """<p>The latest known metered size (in bytes) of data stored in the Archive storage class.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FileSystemSize:
    out: FileSystemSize = {}  # type: ignore[typeddict-item]
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    else:
        out["value"] = 0
    if data.get("Timestamp") is not None:
        import capo_efs.types.timestamp

        out["timestamp"] = capo_efs.types.timestamp._deserialize_json(data["Timestamp"])
    if data.get("ValueInIA") is not None:
        out["value_in_ia"] = data["ValueInIA"]
    if data.get("ValueInStandard") is not None:
        out["value_in_standard"] = data["ValueInStandard"]
    if data.get("ValueInArchive") is not None:
        out["value_in_archive"] = data["ValueInArchive"]
    return out
