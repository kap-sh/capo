"""Generated from Smithy shape ``com.amazonaws.dataexchange#CreateRevisionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dataexchange.types.__boolean
    import capo_dataexchange.types.__string_min0_max16384
    import capo_dataexchange.types.__string_min10_max512
    import capo_dataexchange.types.arn
    import capo_dataexchange.types.id
    import capo_dataexchange.types.map_of__string
    import capo_dataexchange.types.timestamp


class CreateRevisionResponse(TypedDict, closed=True):
    arn: NotRequired["capo_dataexchange.types.arn.Arn"]
    """<p>The ARN for the revision.</p>"""
    comment: NotRequired[
        "capo_dataexchange.types.__string_min0_max16384.__stringMin0Max16384"
    ]
    """<p>An optional comment about the revision.</p>"""
    created_at: NotRequired["capo_dataexchange.types.timestamp.Timestamp"]
    """<p>The date and time that the revision was created, in ISO 8601 format.</p>"""
    data_set_id: NotRequired["capo_dataexchange.types.id.Id"]
    """<p>The unique identifier for the data set associated with the data set revision.</p>"""
    finalized: "capo_dataexchange.types.__boolean.__boolean"
    """<p>To publish a revision to a data set in a product, the revision must first be finalized. Finalizing a revision tells AWS Data Exchange that your changes to the assets in the revision are complete. After it's in this read-only state, you can publish the revision to your products. Finalized revisions can be published through the AWS Data Exchange console or the AWS Marketplace Catalog API, using the StartChangeSet AWS Marketplace Catalog API action. When using the API, revisions are uniquely identified by their ARN.</p>"""
    id: NotRequired["capo_dataexchange.types.id.Id"]
    """<p>The unique identifier for the revision.</p>"""
    source_id: NotRequired["capo_dataexchange.types.id.Id"]
    """<p>The revision ID of the owned revision corresponding to the entitled revision being viewed. This parameter is returned when a revision owner is viewing the entitled copy of its owned revision.</p>"""
    tags: NotRequired["capo_dataexchange.types.map_of__string.MapOf__string"]
    """<p>The tags for the revision.</p>"""
    updated_at: NotRequired["capo_dataexchange.types.timestamp.Timestamp"]
    """<p>The date and time that the revision was last updated, in ISO 8601 format.</p>"""
    revocation_comment: NotRequired[
        "capo_dataexchange.types.__string_min10_max512.__stringMin10Max512"
    ]
    """<p>A required comment to inform subscribers of the reason their access to the revision was revoked.</p>"""
    revoked: "capo_dataexchange.types.__boolean.__boolean"
    """<p>A status indicating that subscribers' access to the revision was revoked.</p>"""
    revoked_at: NotRequired["capo_dataexchange.types.timestamp.Timestamp"]
    """<p>The date and time that the revision was revoked, in ISO 8601 format.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateRevisionResponse:
    out: CreateRevisionResponse = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Comment") is not None:
        out["comment"] = data["Comment"]
    if data.get("CreatedAt") is not None:
        import capo_dataexchange.types.timestamp

        out["created_at"] = capo_dataexchange.types.timestamp._deserialize_json(
            data["CreatedAt"]
        )
    if data.get("DataSetId") is not None:
        out["data_set_id"] = data["DataSetId"]
    if data.get("Finalized") is not None:
        out["finalized"] = data["Finalized"]
    else:
        out["finalized"] = False
    if data.get("Id") is not None:
        out["id"] = data["Id"]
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
    if data.get("RevocationComment") is not None:
        out["revocation_comment"] = data["RevocationComment"]
    if data.get("Revoked") is not None:
        out["revoked"] = data["Revoked"]
    else:
        out["revoked"] = False
    if data.get("RevokedAt") is not None:
        import capo_dataexchange.types.timestamp

        out["revoked_at"] = capo_dataexchange.types.timestamp._deserialize_json(
            data["RevokedAt"]
        )
    return out
