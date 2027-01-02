"""Generated from Smithy shape ``com.amazonaws.mgn#TerminateTargetInstancesResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.job


class TerminateTargetInstancesResponse(TypedDict, closed=True):
    job: NotRequired["capo_mgn.types.job.Job"]
    """<p>Terminate Target instance Job response.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TerminateTargetInstancesResponse:
    out: TerminateTargetInstancesResponse = {}  # type: ignore[typeddict-item]
    if data.get("job") is not None:
        import capo_mgn.types.job

        out["job"] = capo_mgn.types.job._deserialize_json(data["job"])
    return out


def _redact_sensitive(value: TerminateTargetInstancesResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "job" in value:
        import capo_mgn.types.job

        out["job"] = capo_mgn.types.job._redact_sensitive(value["job"])
    return out
