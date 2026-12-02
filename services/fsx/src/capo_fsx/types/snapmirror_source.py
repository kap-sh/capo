"""Generated from Smithy shape ``com.amazonaws.fsx#SnapmirrorSource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.snapmirror_path


class SnapmirrorSource(TypedDict, closed=True):
    path: NotRequired["capo_fsx.types.snapmirror_path.SnapmirrorPath"]
    """<p>The path of the source volume, in the format <code>svm_name:volume_name</code>.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: SnapmirrorSource) -> dict:
    out: dict = {}
    if "path" in value:
        out["Path"] = value["path"]
    return out


def deserialize_aws_json_1_1(data: dict) -> SnapmirrorSource:
    out: SnapmirrorSource = {}  # type: ignore[typeddict-item]
    if data.get("Path") is not None:
        out["path"] = data["Path"]
    return out
