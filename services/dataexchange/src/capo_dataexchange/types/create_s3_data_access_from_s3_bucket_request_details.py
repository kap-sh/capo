"""Generated from Smithy shape ``com.amazonaws.dataexchange#CreateS3DataAccessFromS3BucketRequestDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_dataexchange.types.id
    import capo_dataexchange.types.s3_data_access_asset_source_entry


class CreateS3DataAccessFromS3BucketRequestDetails(TypedDict, closed=True):
    asset_source: "capo_dataexchange.types.s3_data_access_asset_source_entry.S3DataAccessAssetSourceEntry"
    """<p>Details about the S3 data access source asset.</p>"""
    data_set_id: "capo_dataexchange.types.id.Id"
    """<p>The unique identifier for the data set associated with the creation of this Amazon S3 data access.</p>"""
    revision_id: "capo_dataexchange.types.id.Id"
    """<p>The unique identifier for a revision.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateS3DataAccessFromS3BucketRequestDetails) -> dict:
    out: dict = {}
    import capo_dataexchange.types.s3_data_access_asset_source_entry

    out["AssetSource"] = (
        capo_dataexchange.types.s3_data_access_asset_source_entry._serialize_json(
            value["asset_source"]
        )
    )
    out["DataSetId"] = value["data_set_id"]
    out["RevisionId"] = value["revision_id"]
    return out
