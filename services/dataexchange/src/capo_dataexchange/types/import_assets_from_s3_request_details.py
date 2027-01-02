"""Generated from Smithy shape ``com.amazonaws.dataexchange#ImportAssetsFromS3RequestDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_dataexchange.types.id
    import capo_dataexchange.types.list_of_asset_source_entry


class ImportAssetsFromS3RequestDetails(TypedDict, closed=True):
    asset_sources: (
        "capo_dataexchange.types.list_of_asset_source_entry.ListOfAssetSourceEntry"
    )
    """<p>Is a list of Amazon S3 bucket and object key pairs.</p>"""
    data_set_id: "capo_dataexchange.types.id.Id"
    """<p>The unique identifier for the data set associated with this import job.</p>"""
    revision_id: "capo_dataexchange.types.id.Id"
    """<p>The unique identifier for the revision associated with this import request.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ImportAssetsFromS3RequestDetails) -> dict:
    out: dict = {}
    import capo_dataexchange.types.list_of_asset_source_entry

    out["AssetSources"] = (
        capo_dataexchange.types.list_of_asset_source_entry._serialize_json(
            value["asset_sources"]
        )
    )
    out["DataSetId"] = value["data_set_id"]
    out["RevisionId"] = value["revision_id"]
    return out
