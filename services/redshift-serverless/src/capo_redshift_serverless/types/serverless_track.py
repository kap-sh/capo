"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#ServerlessTrack``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift_serverless.types.track_name
    import capo_redshift_serverless.types.update_targets_list


class ServerlessTrack(TypedDict, closed=True):
    track_name: NotRequired["capo_redshift_serverless.types.track_name.TrackName"]
    """<p>The name of the track. Valid values are <code>current</code> and <code>trailing</code>.</p>"""
    workgroup_version: NotRequired["str"]
    """<p>The workgroup version number for the workgroup release.</p>"""
    update_targets: NotRequired[
        "capo_redshift_serverless.types.update_targets_list.UpdateTargetsList"
    ]
    """<p>An array of <code>UpdateTarget</code> objects to update with the track.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ServerlessTrack:
    out: ServerlessTrack = {}  # type: ignore[typeddict-item]
    if data.get("trackName") is not None:
        out["track_name"] = data["trackName"]
    if data.get("workgroupVersion") is not None:
        out["workgroup_version"] = data["workgroupVersion"]
    if data.get("updateTargets") is not None:
        import capo_redshift_serverless.types.update_targets_list

        out["update_targets"] = (
            capo_redshift_serverless.types.update_targets_list._deserialize_aws_json_1_1(
                data["updateTargets"]
            )
        )
    return out
