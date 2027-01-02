"""Generated from Smithy shape ``com.amazonaws.sesv2#DeleteMultiRegionEndpointResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.status


class DeleteMultiRegionEndpointResponse(TypedDict, closed=True):
    status: NotRequired["capo_sesv2.types.status.Status"]
    """<p>A status of the multi-region endpoint (global-endpoint) right after the delete request.</p> <ul> <li> <p> <code>CREATING</code> – The resource is being provisioned.</p> </li> <li> <p> <code>READY</code> – The resource is ready to use.</p> </li> <li> <p> <code>FAILED</code> – The resource failed to be provisioned.</p> </li> <li> <p> <code>DELETING</code> – The resource is being deleted as requested.</p> </li> </ul>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteMultiRegionEndpointResponse:
    out: DeleteMultiRegionEndpointResponse = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_sesv2.types.status

        out["status"] = capo_sesv2.types.status._deserialize_json(data["Status"])
    return out
