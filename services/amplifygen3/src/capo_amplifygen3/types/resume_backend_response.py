"""Generated from Smithy shape ``com.amazonaws.amplifygen3#ResumeBackendResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.backend_status


class ResumeBackendResponse(TypedDict, closed=True):
    status: "capo_amplifygen3.types.backend_status.BackendStatus"
    """<p>The status of the backend after the request. The status is RESUMING, or PAUSING if a pause is still in progress. In that case, the resume starts after the pause finishes.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ResumeBackendResponse) -> dict:
    out: dict = {}
    import capo_amplifygen3.types.backend_status

    out["Status"] = capo_amplifygen3.types.backend_status.serialize_json(
        value["status"]
    )
    return out


def deserialize_json(data: dict) -> ResumeBackendResponse:
    out: ResumeBackendResponse = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_amplifygen3.types.backend_status

        out["status"] = capo_amplifygen3.types.backend_status.deserialize_json(
            data["Status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_amplifygen3.types.backend_status.BackendStatus", ""
        )
    return out
