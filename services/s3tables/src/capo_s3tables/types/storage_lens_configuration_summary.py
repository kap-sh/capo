"""Generated from Smithy shape ``com.amazonaws.s3tables#StorageLensConfigurationSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_s3tables.types.region
    import capo_s3tables.types.storage_lens_arn
    import capo_s3tables.types.storage_lens_configuration_id


class StorageLensConfigurationSummary(TypedDict, closed=True):
    home_region: "capo_s3tables.types.region.Region"
    """<p>The home Region of the S3 Storage Lens configuration. S3 Storage Lens stores the configuration's metrics in this Region.</p>"""
    id: "capo_s3tables.types.storage_lens_configuration_id.StorageLensConfigurationId"
    """<p>The ID of the S3 Storage Lens configuration.</p>"""
    storage_lens_arn: "capo_s3tables.types.storage_lens_arn.StorageLensARN"
    """<p>The Amazon Resource Name (ARN) of the S3 Storage Lens configuration.</p>"""
    is_enabled: NotRequired["bool"]
    """<p>Specifies whether the S3 Storage Lens configuration is enabled.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: StorageLensConfigurationSummary) -> dict:
    out: dict = {}
    out["homeRegion"] = value["home_region"]
    out["id"] = value["id"]
    out["storageLensArn"] = value["storage_lens_arn"]
    if "is_enabled" in value:
        out["isEnabled"] = value["is_enabled"]
    return out


def deserialize_json(data: dict) -> StorageLensConfigurationSummary:
    out: StorageLensConfigurationSummary = {}  # type: ignore[typeddict-item]
    if data.get("homeRegion") is not None:
        out["home_region"] = data["homeRegion"]
    else:
        out["home_region"] = ""
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("storageLensArn") is not None:
        out["storage_lens_arn"] = data["storageLensArn"]
    else:
        out["storage_lens_arn"] = ""
    if data.get("isEnabled") is not None:
        out["is_enabled"] = data["isEnabled"]
    return out
