"""Generated from Smithy shape ``com.amazonaws.tnb#GetSolVnfcResourceInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_tnb.types.get_sol_vnfc_resource_info_metadata


class GetSolVnfcResourceInfo(TypedDict, closed=True):
    metadata: NotRequired[
        "capo_tnb.types.get_sol_vnfc_resource_info_metadata.GetSolVnfcResourceInfoMetadata"
    ]
    """<p>The metadata of the network function compute.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetSolVnfcResourceInfo:
    out: GetSolVnfcResourceInfo = {}  # type: ignore[typeddict-item]
    if data.get("metadata") is not None:
        import capo_tnb.types.get_sol_vnfc_resource_info_metadata

        out["metadata"] = (
            capo_tnb.types.get_sol_vnfc_resource_info_metadata._deserialize_json(
                data["metadata"]
            )
        )
    return out
