"""Generated from Smithy shape ``com.amazonaws.dataexchange#CreateDataSetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dataexchange.types.arn
    import capo_dataexchange.types.asset_type
    import capo_dataexchange.types.description
    import capo_dataexchange.types.id
    import capo_dataexchange.types.map_of__string
    import capo_dataexchange.types.name
    import capo_dataexchange.types.origin
    import capo_dataexchange.types.origin_details
    import capo_dataexchange.types.timestamp


class CreateDataSetResponse(TypedDict, closed=True):
    arn: NotRequired["capo_dataexchange.types.arn.Arn"]
    """<p>The ARN for the data set.</p>"""
    asset_type: NotRequired["capo_dataexchange.types.asset_type.AssetType"]
    """<p>The type of asset that is added to a data set.</p>"""
    created_at: NotRequired["capo_dataexchange.types.timestamp.Timestamp"]
    """<p>The date and time that the data set was created, in ISO 8601 format.</p>"""
    description: NotRequired["capo_dataexchange.types.description.Description"]
    """<p>The description for the data set.</p>"""
    id: NotRequired["capo_dataexchange.types.id.Id"]
    """<p>The unique identifier for the data set.</p>"""
    name: NotRequired["capo_dataexchange.types.name.Name"]
    """<p>The name of the data set.</p>"""
    origin: NotRequired["capo_dataexchange.types.origin.Origin"]
    """<p>A property that defines the data set as OWNED by the account (for providers) or ENTITLED to the account (for subscribers).</p>"""
    origin_details: NotRequired["capo_dataexchange.types.origin_details.OriginDetails"]
    """<p>If the origin of this data set is ENTITLED, includes the details for the product on AWS Marketplace.</p>"""
    source_id: NotRequired["capo_dataexchange.types.id.Id"]
    """<p>The data set ID of the owned data set corresponding to the entitled data set being viewed. This parameter is returned when a data set owner is viewing the entitled copy of its owned data set.</p>"""
    tags: NotRequired["capo_dataexchange.types.map_of__string.MapOf__string"]
    """<p>The tags for the data set.</p>"""
    updated_at: NotRequired["capo_dataexchange.types.timestamp.Timestamp"]
    """<p>The date and time that the data set was last updated, in ISO 8601 format.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateDataSetResponse:
    out: CreateDataSetResponse = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("AssetType") is not None:
        out["asset_type"] = data["AssetType"]
    if data.get("CreatedAt") is not None:
        import capo_dataexchange.types.timestamp

        out["created_at"] = capo_dataexchange.types.timestamp._deserialize_json(
            data["CreatedAt"]
        )
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Origin") is not None:
        out["origin"] = data["Origin"]
    if data.get("OriginDetails") is not None:
        import capo_dataexchange.types.origin_details

        out["origin_details"] = (
            capo_dataexchange.types.origin_details._deserialize_json(
                data["OriginDetails"]
            )
        )
    if data.get("SourceId") is not None:
        out["source_id"] = data["SourceId"]
    if data.get("Tags") is not None:
        import capo_dataexchange.types.map_of__string

        out["tags"] = capo_dataexchange.types.map_of__string._deserialize_json(
            data["Tags"]
        )
    if data.get("UpdatedAt") is not None:
        import capo_dataexchange.types.timestamp

        out["updated_at"] = capo_dataexchange.types.timestamp._deserialize_json(
            data["UpdatedAt"]
        )
    return out
