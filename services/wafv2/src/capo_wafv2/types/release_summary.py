"""Generated from Smithy shape ``com.amazonaws.wafv2#ReleaseSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wafv2.types.timestamp
    import capo_wafv2.types.version_key_string


class ReleaseSummary(TypedDict, closed=True):
    release_version: NotRequired["capo_wafv2.types.version_key_string.VersionKeyString"]
    """<p>The release version. </p>"""
    timestamp: NotRequired["capo_wafv2.types.timestamp.Timestamp"]
    """<p>The timestamp of the release. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ReleaseSummary:
    out: ReleaseSummary = {}  # type: ignore[typeddict-item]
    if data.get("ReleaseVersion") is not None:
        out["release_version"] = data["ReleaseVersion"]
    if data.get("Timestamp") is not None:
        import capo_wafv2.types.timestamp

        out["timestamp"] = capo_wafv2.types.timestamp._deserialize_aws_json_1_1(
            data["Timestamp"]
        )
    return out
