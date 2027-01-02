"""Generated from Smithy shape ``com.amazonaws.workspacesthinclient#GetSoftwareSetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces_thin_client.types.software_set


class GetSoftwareSetResponse(TypedDict, closed=True):
    software_set: NotRequired[
        "capo_workspaces_thin_client.types.software_set.SoftwareSet"
    ]
    """<p>Describes a software set.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetSoftwareSetResponse:
    out: GetSoftwareSetResponse = {}  # type: ignore[typeddict-item]
    if data.get("softwareSet") is not None:
        import capo_workspaces_thin_client.types.software_set

        out["software_set"] = (
            capo_workspaces_thin_client.types.software_set._deserialize_json(
                data["softwareSet"]
            )
        )
    return out
