"""Generated from Smithy shape ``com.amazonaws.odb#DbServerPatchingDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_odb.types.db_server_patching_status


class DbServerPatchingDetails(TypedDict, closed=True):
    estimated_patch_duration: NotRequired["int"]
    """<p>Estimated time, in minutes, to patch one database server.</p>"""
    patching_status: NotRequired[
        "capo_odb.types.db_server_patching_status.DbServerPatchingStatus"
    ]
    """<p>The status of the patching operation. Possible values are <code>SCHEDULED</code>, <code>MAINTENANCE_IN_PROGRESS</code>, <code>FAILED</code>, and <code>COMPLETE</code>.</p>"""
    time_patching_ended: NotRequired["str"]
    """<p>The time when the patching operation ended.</p>"""
    time_patching_started: NotRequired["str"]
    """<p>The time when the patching operation started.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DbServerPatchingDetails:
    out: DbServerPatchingDetails = {}  # type: ignore[typeddict-item]
    if data.get("estimatedPatchDuration") is not None:
        out["estimated_patch_duration"] = data["estimatedPatchDuration"]
    if data.get("patchingStatus") is not None:
        import capo_odb.types.db_server_patching_status

        out["patching_status"] = (
            capo_odb.types.db_server_patching_status._deserialize_aws_json_1_0(
                data["patchingStatus"]
            )
        )
    if data.get("timePatchingEnded") is not None:
        out["time_patching_ended"] = data["timePatchingEnded"]
    if data.get("timePatchingStarted") is not None:
        out["time_patching_started"] = data["timePatchingStarted"]
    return out
