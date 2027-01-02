"""Generated from Smithy shape ``com.amazonaws.kafkaconnect#CustomPluginFileDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafkaconnect.types.__long
    import capo_kafkaconnect.types.__string


class CustomPluginFileDescription(TypedDict, closed=True):
    file_md5: NotRequired["capo_kafkaconnect.types.__string.__string"]
    """<p>The hex-encoded MD5 checksum of the custom plugin file. You can use it to validate the file.</p>"""
    file_size: "capo_kafkaconnect.types.__long.__long"
    """<p>The size in bytes of the custom plugin file. You can use it to validate the file.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CustomPluginFileDescription:
    out: CustomPluginFileDescription = {}  # type: ignore[typeddict-item]
    if data.get("fileMd5") is not None:
        out["file_md5"] = data["fileMd5"]
    if data.get("fileSize") is not None:
        out["file_size"] = data["fileSize"]
    else:
        out["file_size"] = 0
    return out
