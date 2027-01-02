"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#UpdateSnapshotCopyConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_redshift_serverless.errors import DeserializationError

if TYPE_CHECKING:
    import capo_redshift_serverless.types.snapshot_copy_configuration


class UpdateSnapshotCopyConfigurationResponse(TypedDict, closed=True):
    snapshot_copy_configuration: "capo_redshift_serverless.types.snapshot_copy_configuration.SnapshotCopyConfiguration"
    """<p>The updated snapshot copy configuration object.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateSnapshotCopyConfigurationResponse:
    out: UpdateSnapshotCopyConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("snapshotCopyConfiguration") is not None:
        import capo_redshift_serverless.types.snapshot_copy_configuration

        out["snapshot_copy_configuration"] = (
            capo_redshift_serverless.types.snapshot_copy_configuration._deserialize_aws_json_1_1(
                data["snapshotCopyConfiguration"]
            )
        )
    else:
        raise DeserializationError(
            "UpdateSnapshotCopyConfigurationResponse.snapshot_copy_configuration required"
        )
    return out
