"""Generated from Smithy shape ``com.amazonaws.glue#OrphanFileDeletionConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.iceberg_orphan_file_deletion_configuration


class OrphanFileDeletionConfiguration(TypedDict, closed=True):
    iceberg_configuration: NotRequired[
        "capo_glue.types.iceberg_orphan_file_deletion_configuration.IcebergOrphanFileDeletionConfiguration"
    ]
    """<p>The configuration for an Iceberg orphan file deletion optimizer.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: OrphanFileDeletionConfiguration) -> dict:
    out: dict = {}
    if "iceberg_configuration" in value:
        import capo_glue.types.iceberg_orphan_file_deletion_configuration

        out["icebergConfiguration"] = (
            capo_glue.types.iceberg_orphan_file_deletion_configuration._serialize_aws_json_1_1(
                value["iceberg_configuration"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> OrphanFileDeletionConfiguration:
    out: OrphanFileDeletionConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("icebergConfiguration") is not None:
        import capo_glue.types.iceberg_orphan_file_deletion_configuration

        out["iceberg_configuration"] = (
            capo_glue.types.iceberg_orphan_file_deletion_configuration._deserialize_aws_json_1_1(
                data["icebergConfiguration"]
            )
        )
    return out
