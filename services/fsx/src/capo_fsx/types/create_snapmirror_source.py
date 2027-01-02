"""Generated from Smithy shape ``com.amazonaws.fsx#CreateSnapmirrorSource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.snapmirror_path


class CreateSnapmirrorSource(TypedDict, closed=True):
    path: NotRequired["capo_fsx.types.snapmirror_path.SnapmirrorPath"]
    """<p>Specifies the path of the source volume, in the format <code>svm_name:volume_name</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateSnapmirrorSource) -> dict:
    out: dict = {}
    if "path" in value:
        out["Path"] = value["path"]
    return out
