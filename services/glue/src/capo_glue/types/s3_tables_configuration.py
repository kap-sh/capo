"""Generated from Smithy shape ``com.amazonaws.glue#S3TablesConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.export_encryption_configuration


class S3TablesConfiguration(TypedDict, closed=True):
    encryption_configuration: NotRequired[
        "capo_glue.types.export_encryption_configuration.ExportEncryptionConfiguration"
    ]
    """<p>The encryption configuration for the table bucket that holds the exported catalog metadata. It applies only when Glue creates the table bucket.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: S3TablesConfiguration) -> dict:
    out: dict = {}
    if "encryption_configuration" in value:
        import capo_glue.types.export_encryption_configuration

        out["EncryptionConfiguration"] = (
            capo_glue.types.export_encryption_configuration._serialize_aws_json_1_1(
                value["encryption_configuration"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> S3TablesConfiguration:
    out: S3TablesConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("EncryptionConfiguration") is not None:
        import capo_glue.types.export_encryption_configuration

        out["encryption_configuration"] = (
            capo_glue.types.export_encryption_configuration._deserialize_aws_json_1_1(
                data["EncryptionConfiguration"]
            )
        )
    return out
