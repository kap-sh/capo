"""Generated from Smithy shape ``com.amazonaws.codecommit#Folder``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.object_id
    import capo_codecommit.types.path


class Folder(TypedDict, closed=True):
    tree_id: NotRequired["capo_codecommit.types.object_id.ObjectId"]
    """<p>The full SHA-1 pointer of the tree information for the commit that contains the folder.</p>"""
    absolute_path: NotRequired["capo_codecommit.types.path.Path"]
    """<p>The fully qualified path of the folder in the repository.</p>"""
    relative_path: NotRequired["capo_codecommit.types.path.Path"]
    """<p>The relative path of the specified folder from the folder where the query originated.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Folder:
    out: Folder = {}  # type: ignore[typeddict-item]
    if data.get("treeId") is not None:
        out["tree_id"] = data["treeId"]
    if data.get("absolutePath") is not None:
        out["absolute_path"] = data["absolutePath"]
    if data.get("relativePath") is not None:
        out["relative_path"] = data["relativePath"]
    return out
