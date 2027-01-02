"""Generated from Smithy shape ``com.amazonaws.codecommit#FileVersion``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.commit
    import capo_codecommit.types.object_id
    import capo_codecommit.types.path
    import capo_codecommit.types.revision_children


class FileVersion(TypedDict, closed=True):
    commit: NotRequired["capo_codecommit.types.commit.Commit"]
    blob_id: NotRequired["capo_codecommit.types.object_id.ObjectId"]
    """<p>The blob ID of the object that represents the content of the file in this version.</p>"""
    path: NotRequired["capo_codecommit.types.path.Path"]
    """<p>The name and path of the file at which this blob is indexed which contains the data for this version of the file. This value will vary between file versions if a file is renamed or if its path changes.</p>"""
    revision_children: NotRequired[
        "capo_codecommit.types.revision_children.RevisionChildren"
    ]
    """<p>An array of commit IDs that contain more recent versions of this file. If there are no additional versions of the file, this array will be empty.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> FileVersion:
    out: FileVersion = {}  # type: ignore[typeddict-item]
    if data.get("commit") is not None:
        import capo_codecommit.types.commit

        out["commit"] = capo_codecommit.types.commit._deserialize_aws_json_1_1(
            data["commit"]
        )
    if data.get("blobId") is not None:
        out["blob_id"] = data["blobId"]
    if data.get("path") is not None:
        out["path"] = data["path"]
    if data.get("revisionChildren") is not None:
        import capo_codecommit.types.revision_children

        out["revision_children"] = (
            capo_codecommit.types.revision_children._deserialize_aws_json_1_1(
                data["revisionChildren"]
            )
        )
    return out
