"""Generated from Smithy shape ``com.amazonaws.pcaconnectorad#GetTemplateGroupAccessControlEntryResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pca_connector_ad.types.access_control_entry


class GetTemplateGroupAccessControlEntryResponse(TypedDict, closed=True):
    access_control_entry: NotRequired[
        "capo_pca_connector_ad.types.access_control_entry.AccessControlEntry"
    ]
    """<p>An access control entry allows or denies an Active Directory group from enrolling and/or autoenrolling with a template.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetTemplateGroupAccessControlEntryResponse:
    out: GetTemplateGroupAccessControlEntryResponse = {}  # type: ignore[typeddict-item]
    if data.get("AccessControlEntry") is not None:
        import capo_pca_connector_ad.types.access_control_entry

        out["access_control_entry"] = (
            capo_pca_connector_ad.types.access_control_entry._deserialize_json(
                data["AccessControlEntry"]
            )
        )
    return out
