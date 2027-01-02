"""Generated from Smithy shape ``com.amazonaws.codeconnections#UpdateSyncConfigurationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_codeconnections.errors import DeserializationError

if TYPE_CHECKING:
    import capo_codeconnections.types.sync_configuration


class UpdateSyncConfigurationOutput(TypedDict, closed=True):
    sync_configuration: (
        "capo_codeconnections.types.sync_configuration.SyncConfiguration"
    )
    """<p>The information returned for the sync configuration to be updated.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> UpdateSyncConfigurationOutput:
    out: UpdateSyncConfigurationOutput = {}  # type: ignore[typeddict-item]
    if data.get("SyncConfiguration") is not None:
        import capo_codeconnections.types.sync_configuration

        out["sync_configuration"] = (
            capo_codeconnections.types.sync_configuration._deserialize_aws_json_1_0(
                data["SyncConfiguration"]
            )
        )
    else:
        raise DeserializationError(
            "UpdateSyncConfigurationOutput.sync_configuration required"
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> UpdateSyncConfigurationOutput:
    out: UpdateSyncConfigurationOutput = {}  # type: ignore[typeddict-item]
    if data.get("SyncConfiguration") is not None:
        import capo_codeconnections.types.sync_configuration

        out["sync_configuration"] = (
            capo_codeconnections.types.sync_configuration._deserialize_cbor(
                data["SyncConfiguration"]
            )
        )
    else:
        raise DeserializationError(
            "UpdateSyncConfigurationOutput.sync_configuration required"
        )
    return out
