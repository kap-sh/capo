"""Generated from Smithy shape ``com.amazonaws.ec2#DeleteTrafficMirrorSessionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.traffic_mirror_session_id


class DeleteTrafficMirrorSessionRequest(TypedDict, closed=True):
    traffic_mirror_session_id: NotRequired[
        "capo_ec2.types.traffic_mirror_session_id.TrafficMirrorSessionId"
    ]
    """<p>The ID of the Traffic Mirror session.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: DeleteTrafficMirrorSessionRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "traffic_mirror_session_id" in value:
        pairs.append(
            (
                f"{key_prefix}TrafficMirrorSessionId",
                str(value["traffic_mirror_session_id"]),
            )
        )
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
