"""Generated from Smithy shape ``com.amazonaws.codecommit#FileSizes``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.file_size


class FileSizes(TypedDict, closed=True):
    source: "capo_codecommit.types.file_size.FileSize"
    """<p>The size of a file in the source of a merge or pull request.</p>"""
    destination: "capo_codecommit.types.file_size.FileSize"
    """<p>The size of a file in the destination of a merge or pull request.</p>"""
    base: "capo_codecommit.types.file_size.FileSize"
    """<p>The size of a file in the base of a merge or pull request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> FileSizes:
    out: FileSizes = {}  # type: ignore[typeddict-item]
    if data.get("source") is not None:
        out["source"] = data["source"]
    else:
        out["source"] = 0
    if data.get("destination") is not None:
        out["destination"] = data["destination"]
    else:
        out["destination"] = 0
    if data.get("base") is not None:
        out["base"] = data["base"]
    else:
        out["base"] = 0
    return out
