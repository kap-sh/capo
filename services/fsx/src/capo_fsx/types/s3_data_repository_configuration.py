"""Generated from Smithy shape ``com.amazonaws.fsx#S3DataRepositoryConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.auto_export_policy
    import capo_fsx.types.auto_import_policy


class S3DataRepositoryConfiguration(TypedDict, closed=True):
    auto_import_policy: NotRequired[
        "capo_fsx.types.auto_import_policy.AutoImportPolicy"
    ]
    """<p>Specifies the type of updated objects (new, changed, deleted) that will be automatically imported from the linked S3 bucket to your file system.</p>"""
    auto_export_policy: NotRequired[
        "capo_fsx.types.auto_export_policy.AutoExportPolicy"
    ]
    """<p>Specifies the type of updated objects (new, changed, deleted) that will be automatically exported from your file system to the linked S3 bucket.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: S3DataRepositoryConfiguration) -> dict:
    out: dict = {}
    if "auto_import_policy" in value:
        import capo_fsx.types.auto_import_policy

        out["AutoImportPolicy"] = (
            capo_fsx.types.auto_import_policy._serialize_aws_json_1_1(
                value["auto_import_policy"]
            )
        )
    if "auto_export_policy" in value:
        import capo_fsx.types.auto_export_policy

        out["AutoExportPolicy"] = (
            capo_fsx.types.auto_export_policy._serialize_aws_json_1_1(
                value["auto_export_policy"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> S3DataRepositoryConfiguration:
    out: S3DataRepositoryConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("AutoImportPolicy") is not None:
        import capo_fsx.types.auto_import_policy

        out["auto_import_policy"] = (
            capo_fsx.types.auto_import_policy._deserialize_aws_json_1_1(
                data["AutoImportPolicy"]
            )
        )
    if data.get("AutoExportPolicy") is not None:
        import capo_fsx.types.auto_export_policy

        out["auto_export_policy"] = (
            capo_fsx.types.auto_export_policy._deserialize_aws_json_1_1(
                data["AutoExportPolicy"]
            )
        )
    return out
