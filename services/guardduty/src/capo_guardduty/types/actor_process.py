"""Generated from Smithy shape ``com.amazonaws.guardduty#ActorProcess``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.process_name
    import capo_guardduty.types.process_path
    import capo_guardduty.types.process_sha256


class ActorProcess(TypedDict, closed=True):
    name: NotRequired["capo_guardduty.types.process_name.ProcessName"]
    """<p>The name of the process as it appears in the system.</p>"""
    path: NotRequired["capo_guardduty.types.process_path.ProcessPath"]
    """<p>The full file path to the process executable on the system.</p>"""
    sha256: NotRequired["capo_guardduty.types.process_sha256.ProcessSha256"]
    """<p>The SHA256 hash of the process executable file, which can be used for identification and verification purposes.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ActorProcess:
    out: ActorProcess = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("path") is not None:
        out["path"] = data["path"]
    if data.get("sha256") is not None:
        out["sha256"] = data["sha256"]
    return out
