"""Generated from Smithy shape ``com.amazonaws.drs#StartFailbackLaunchResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_drs.types.job


class StartFailbackLaunchResponse(TypedDict, closed=True):
    job: NotRequired["capo_drs.types.job.Job"]
    """<p>The failback launch Job.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StartFailbackLaunchResponse:
    out: StartFailbackLaunchResponse = {}  # type: ignore[typeddict-item]
    if data.get("job") is not None:
        import capo_drs.types.job

        out["job"] = capo_drs.types.job._deserialize_json(data["job"])
    return out


def _redact_sensitive(value: StartFailbackLaunchResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "job" in value:
        import capo_drs.types.job

        out["job"] = capo_drs.types.job._redact_sensitive(value["job"])
    return out
