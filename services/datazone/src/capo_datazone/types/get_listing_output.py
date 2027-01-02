"""Generated from Smithy shape ``com.amazonaws.datazone#GetListingOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.created_at
    import capo_datazone.types.created_by
    import capo_datazone.types.description
    import capo_datazone.types.domain_id
    import capo_datazone.types.listing_id
    import capo_datazone.types.listing_item
    import capo_datazone.types.listing_name
    import capo_datazone.types.listing_status
    import capo_datazone.types.revision
    import capo_datazone.types.updated_at
    import capo_datazone.types.updated_by


class GetListingOutput(TypedDict, closed=True):
    domain_id: "capo_datazone.types.domain_id.DomainId"
    """<p>The ID of the Amazon DataZone domain.</p>"""
    id: "capo_datazone.types.listing_id.ListingId"
    """<p>The ID of the listing.</p>"""
    listing_revision: "capo_datazone.types.revision.Revision"
    """<p>The revision of a listing.</p>"""
    created_at: NotRequired["capo_datazone.types.created_at.CreatedAt"]
    """<p>The timestamp of when the listing was created.</p>"""
    updated_at: NotRequired["capo_datazone.types.updated_at.UpdatedAt"]
    """<p>The timestamp of when the listing was updated.</p>"""
    created_by: NotRequired["capo_datazone.types.created_by.CreatedBy"]
    """<p>The Amazon DataZone user who created the listing.</p>"""
    updated_by: NotRequired["capo_datazone.types.updated_by.UpdatedBy"]
    """<p>The Amazon DataZone user who updated the listing.</p>"""
    item: NotRequired["capo_datazone.types.listing_item.ListingItem"]
    """<p>The details of a listing.</p>"""
    name: NotRequired["capo_datazone.types.listing_name.ListingName"]
    """<p>The name of the listing.</p>"""
    description: NotRequired["capo_datazone.types.description.Description"]
    """<p>The description of the listing.</p>"""
    status: NotRequired["capo_datazone.types.listing_status.ListingStatus"]
    """<p>The status of the listing.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetListingOutput:
    out: GetListingOutput = {}  # type: ignore[typeddict-item]
    if data.get("domainId") is not None:
        out["domain_id"] = data["domainId"]
    else:
        out["domain_id"] = ""
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("listingRevision") is not None:
        out["listing_revision"] = data["listingRevision"]
    else:
        out["listing_revision"] = ""
    if data.get("createdAt") is not None:
        import capo_datazone.types.created_at

        out["created_at"] = capo_datazone.types.created_at._deserialize_json(
            data["createdAt"]
        )
    if data.get("updatedAt") is not None:
        import capo_datazone.types.updated_at

        out["updated_at"] = capo_datazone.types.updated_at._deserialize_json(
            data["updatedAt"]
        )
    if data.get("createdBy") is not None:
        out["created_by"] = data["createdBy"]
    if data.get("updatedBy") is not None:
        out["updated_by"] = data["updatedBy"]
    if data.get("item") is not None:
        import capo_datazone.types.listing_item

        out["item"] = capo_datazone.types.listing_item._deserialize_json(data["item"])
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("status") is not None:
        import capo_datazone.types.listing_status

        out["status"] = capo_datazone.types.listing_status._deserialize_json(
            data["status"]
        )
    return out


def _redact_sensitive(value: GetListingOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "item" in value:
        import capo_datazone.types.listing_item

        out["item"] = capo_datazone.types.listing_item._redact_sensitive(value["item"])
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    return out
