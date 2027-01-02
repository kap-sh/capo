"""Generated from Smithy shape ``com.amazonaws.codecommit#SubModule``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.object_id
    import capo_codecommit.types.path


class SubModule(TypedDict, closed=True):
    commit_id: NotRequired["capo_codecommit.types.object_id.ObjectId"]
    """<p>The commit ID that contains the reference to the submodule.</p>"""
    absolute_path: NotRequired["capo_codecommit.types.path.Path"]
    """<p>The fully qualified path to the folder that contains the reference to the submodule.</p>"""
    relative_path: NotRequired["capo_codecommit.types.path.Path"]
    """<p>The relative path of the submodule from the folder where the query originated.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SubModule:
    out: SubModule = {}  # type: ignore[typeddict-item]
    if data.get("commitId") is not None:
        out["commit_id"] = data["commitId"]
    if data.get("absolutePath") is not None:
        out["absolute_path"] = data["absolutePath"]
    if data.get("relativePath") is not None:
        out["relative_path"] = data["relativePath"]
    return out
