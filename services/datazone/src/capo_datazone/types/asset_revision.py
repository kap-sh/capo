"""Generated from Smithy shape ``com.amazonaws.datazone#AssetRevision``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.asset_id
    import capo_datazone.types.created_at
    import capo_datazone.types.created_by
    import capo_datazone.types.domain_id
    import capo_datazone.types.revision


class AssetRevision(TypedDict, closed=True):
    domain_id: NotRequired["capo_datazone.types.domain_id.DomainId"]
    """<p>The Amazon DataZone user who created the inventory asset.</p>"""
    id: NotRequired["capo_datazone.types.asset_id.AssetId"]
    """<p>The identifier of the inventory asset revision.</p>"""
    revision: NotRequired["capo_datazone.types.revision.Revision"]
    """<p>The revision details of the inventory asset.</p>"""
    created_by: NotRequired["capo_datazone.types.created_by.CreatedBy"]
    """<p>The Amazon DataZone user who created the asset revision.</p>"""
    created_at: NotRequired["capo_datazone.types.created_at.CreatedAt"]
    """<p>The timestamp of when an inventory asset revison was created.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AssetRevision:
    out: AssetRevision = {}  # type: ignore[typeddict-item]
    if data.get("domainId") is not None:
        out["domain_id"] = data["domainId"]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("revision") is not None:
        out["revision"] = data["revision"]
    if data.get("createdBy") is not None:
        out["created_by"] = data["createdBy"]
    if data.get("createdAt") is not None:
        import capo_datazone.types.created_at

        out["created_at"] = capo_datazone.types.created_at._deserialize_json(
            data["createdAt"]
        )
    return out
