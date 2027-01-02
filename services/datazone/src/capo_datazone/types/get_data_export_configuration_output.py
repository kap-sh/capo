"""Generated from Smithy shape ``com.amazonaws.datazone#GetDataExportConfigurationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.configuration_status
    import capo_datazone.types.created_at
    import capo_datazone.types.encryption_configuration
    import capo_datazone.types.updated_at


class GetDataExportConfigurationOutput(TypedDict, closed=True):
    is_export_enabled: NotRequired["bool"]
    """<p>Specifies whether the export is enabled.</p>"""
    status: NotRequired["capo_datazone.types.configuration_status.ConfigurationStatus"]
    """<p>The status of the data export configuration.</p>"""
    encryption_configuration: NotRequired[
        "capo_datazone.types.encryption_configuration.EncryptionConfiguration"
    ]
    """<p>The encryption configuration as part of the data export configuration details.</p>"""
    s3_table_bucket_arn: NotRequired["str"]
    """<p>The Amazon S3 table bucket ARN as part of the data export configuration details.</p>"""
    created_at: NotRequired["capo_datazone.types.created_at.CreatedAt"]
    """<p>The timestamp at which the data export configuration report was created.</p>"""
    updated_at: NotRequired["capo_datazone.types.updated_at.UpdatedAt"]
    """<p>The timestamp at which the data export configuration report was updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetDataExportConfigurationOutput:
    out: GetDataExportConfigurationOutput = {}  # type: ignore[typeddict-item]
    if data.get("isExportEnabled") is not None:
        out["is_export_enabled"] = data["isExportEnabled"]
    if data.get("status") is not None:
        import capo_datazone.types.configuration_status

        out["status"] = capo_datazone.types.configuration_status._deserialize_json(
            data["status"]
        )
    if data.get("encryptionConfiguration") is not None:
        import capo_datazone.types.encryption_configuration

        out["encryption_configuration"] = (
            capo_datazone.types.encryption_configuration._deserialize_json(
                data["encryptionConfiguration"]
            )
        )
    if data.get("s3TableBucketArn") is not None:
        out["s3_table_bucket_arn"] = data["s3TableBucketArn"]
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
    return out
