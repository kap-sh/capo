"""Generated from Smithy shape ``com.amazonaws.codecommit#Difference``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.blob_metadata
    import capo_codecommit.types.change_type_enum


class Difference(TypedDict, closed=True):
    before_blob: NotRequired["capo_codecommit.types.blob_metadata.BlobMetadata"]
    """<p>Information about a <code>beforeBlob</code> data type object, including the ID, the file mode permission code, and the path.</p>"""
    after_blob: NotRequired["capo_codecommit.types.blob_metadata.BlobMetadata"]
    """<p>Information about an <code>afterBlob</code> data type object, including the ID, the file mode permission code, and the path.</p>"""
    change_type: NotRequired["capo_codecommit.types.change_type_enum.ChangeTypeEnum"]
    """<p>Whether the change type of the difference is an addition (A), deletion (D), or modification (M).</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Difference:
    out: Difference = {}  # type: ignore[typeddict-item]
    if data.get("beforeBlob") is not None:
        import capo_codecommit.types.blob_metadata

        out["before_blob"] = (
            capo_codecommit.types.blob_metadata._deserialize_aws_json_1_1(
                data["beforeBlob"]
            )
        )
    if data.get("afterBlob") is not None:
        import capo_codecommit.types.blob_metadata

        out["after_blob"] = (
            capo_codecommit.types.blob_metadata._deserialize_aws_json_1_1(
                data["afterBlob"]
            )
        )
    if data.get("changeType") is not None:
        import capo_codecommit.types.change_type_enum

        out["change_type"] = (
            capo_codecommit.types.change_type_enum._deserialize_aws_json_1_1(
                data["changeType"]
            )
        )
    return out
