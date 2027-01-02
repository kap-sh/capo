"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#UpdateTarget``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift_serverless.types.track_name


class UpdateTarget(TypedDict, closed=True):
    track_name: NotRequired["capo_redshift_serverless.types.track_name.TrackName"]
    """<p>The name of the new track.</p>"""
    workgroup_version: NotRequired["str"]
    """<p>The workgroup version for the new track.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateTarget:
    out: UpdateTarget = {}  # type: ignore[typeddict-item]
    if data.get("trackName") is not None:
        out["track_name"] = data["trackName"]
    if data.get("workgroupVersion") is not None:
        out["workgroup_version"] = data["workgroupVersion"]
    return out
