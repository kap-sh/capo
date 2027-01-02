"""Generated from Smithy shape ``com.amazonaws.dataexchange#Details``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dataexchange.types.import_asset_from_signed_url_job_error_details
    import capo_dataexchange.types.list_of_asset_source_entry


class Details(TypedDict, closed=True):
    import_asset_from_signed_url_job_error_details: NotRequired[
        "capo_dataexchange.types.import_asset_from_signed_url_job_error_details.ImportAssetFromSignedUrlJobErrorDetails"
    ]
    """<p>Information about the job error.</p>"""
    import_assets_from_s3_job_error_details: NotRequired[
        "capo_dataexchange.types.list_of_asset_source_entry.ListOfAssetSourceEntry"
    ]
    """<p>Details about the job error.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Details:
    out: Details = {}  # type: ignore[typeddict-item]
    if data.get("ImportAssetFromSignedUrlJobErrorDetails") is not None:
        import capo_dataexchange.types.import_asset_from_signed_url_job_error_details

        out["import_asset_from_signed_url_job_error_details"] = (
            capo_dataexchange.types.import_asset_from_signed_url_job_error_details._deserialize_json(
                data["ImportAssetFromSignedUrlJobErrorDetails"]
            )
        )
    if data.get("ImportAssetsFromS3JobErrorDetails") is not None:
        import capo_dataexchange.types.list_of_asset_source_entry

        out["import_assets_from_s3_job_error_details"] = (
            capo_dataexchange.types.list_of_asset_source_entry._deserialize_json(
                data["ImportAssetsFromS3JobErrorDetails"]
            )
        )
    return out
