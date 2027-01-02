"""Generated from Smithy shape ``com.amazonaws.codestarconnections#GetSyncConfigurationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_codestar_connections.errors import DeserializationError

if TYPE_CHECKING:
    import capo_codestar_connections.types.sync_configuration


class GetSyncConfigurationOutput(TypedDict, closed=True):
    sync_configuration: (
        "capo_codestar_connections.types.sync_configuration.SyncConfiguration"
    )
    """<p>The details about the sync configuration for which you want to retrieve information.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> GetSyncConfigurationOutput:
    out: GetSyncConfigurationOutput = {}  # type: ignore[typeddict-item]
    if data.get("SyncConfiguration") is not None:
        import capo_codestar_connections.types.sync_configuration

        out["sync_configuration"] = (
            capo_codestar_connections.types.sync_configuration._deserialize_aws_json_1_0(
                data["SyncConfiguration"]
            )
        )
    else:
        raise DeserializationError(
            "GetSyncConfigurationOutput.sync_configuration required"
        )
    return out
