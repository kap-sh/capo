"""Generated from Smithy shape ``com.amazonaws.codeconnections#GetSyncBlockerSummaryInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_codeconnections.types.resource_name
    import capo_codeconnections.types.sync_configuration_type


class GetSyncBlockerSummaryInput(TypedDict, closed=True):
    sync_type: (
        "capo_codeconnections.types.sync_configuration_type.SyncConfigurationType"
    )
    """<p>The sync type for the sync blocker summary.</p>"""
    resource_name: "capo_codeconnections.types.resource_name.ResourceName"
    """<p>The name of the Amazon Web Services resource currently blocked from automatically being synced from a Git repository.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: GetSyncBlockerSummaryInput) -> dict:
    out: dict = {}
    import capo_codeconnections.types.sync_configuration_type

    out["SyncType"] = (
        capo_codeconnections.types.sync_configuration_type._serialize_aws_json_1_0(
            value["sync_type"]
        )
    )
    out["ResourceName"] = value["resource_name"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GetSyncBlockerSummaryInput) -> dict:
    out: dict = {}
    import capo_codeconnections.types.sync_configuration_type

    out["SyncType"] = (
        capo_codeconnections.types.sync_configuration_type._serialize_cbor(
            value["sync_type"]
        )
    )
    out["ResourceName"] = value["resource_name"]
    return out
