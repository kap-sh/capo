"""Generated from Smithy shape ``com.amazonaws.wafv2#MobileSdkRelease``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wafv2.types.release_notes
    import capo_wafv2.types.tag_list
    import capo_wafv2.types.timestamp
    import capo_wafv2.types.version_key_string


class MobileSdkRelease(TypedDict, closed=True):
    release_version: NotRequired["capo_wafv2.types.version_key_string.VersionKeyString"]
    """<p>The release version. </p>"""
    timestamp: NotRequired["capo_wafv2.types.timestamp.Timestamp"]
    """<p>The timestamp of the release. </p>"""
    release_notes: NotRequired["capo_wafv2.types.release_notes.ReleaseNotes"]
    """<p>Notes describing the release.</p>"""
    tags: NotRequired["capo_wafv2.types.tag_list.TagList"]
    """<p>Tags that are associated with the release. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> MobileSdkRelease:
    out: MobileSdkRelease = {}  # type: ignore[typeddict-item]
    if data.get("ReleaseVersion") is not None:
        out["release_version"] = data["ReleaseVersion"]
    if data.get("Timestamp") is not None:
        import capo_wafv2.types.timestamp

        out["timestamp"] = capo_wafv2.types.timestamp._deserialize_aws_json_1_1(
            data["Timestamp"]
        )
    if data.get("ReleaseNotes") is not None:
        out["release_notes"] = data["ReleaseNotes"]
    if data.get("Tags") is not None:
        import capo_wafv2.types.tag_list

        out["tags"] = capo_wafv2.types.tag_list._deserialize_aws_json_1_1(data["Tags"])
    return out
