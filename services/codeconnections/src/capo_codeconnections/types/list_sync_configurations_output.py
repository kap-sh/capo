"""Generated from Smithy shape ``com.amazonaws.codeconnections#ListSyncConfigurationsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codeconnections.types.sharp_next_token
    import capo_codeconnections.types.sync_configuration_list


class ListSyncConfigurationsOutput(TypedDict, closed=True):
    sync_configurations: (
        "capo_codeconnections.types.sync_configuration_list.SyncConfigurationList"
    )
    """<p>The list of repository sync definitions returned by the request.</p>"""
    next_token: NotRequired[
        "capo_codeconnections.types.sharp_next_token.SharpNextToken"
    ]
    """<p>An enumeration token that allows the operation to batch the next results of the operation.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListSyncConfigurationsOutput:
    out: ListSyncConfigurationsOutput = {}  # type: ignore[typeddict-item]
    if data.get("SyncConfigurations") is not None:
        import capo_codeconnections.types.sync_configuration_list

        out["sync_configurations"] = (
            capo_codeconnections.types.sync_configuration_list._deserialize_aws_json_1_0(
                data["SyncConfigurations"]
            )
        )
    else:
        out["sync_configurations"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListSyncConfigurationsOutput:
    out: ListSyncConfigurationsOutput = {}  # type: ignore[typeddict-item]
    if data.get("SyncConfigurations") is not None:
        import capo_codeconnections.types.sync_configuration_list

        out["sync_configurations"] = (
            capo_codeconnections.types.sync_configuration_list._deserialize_cbor(
                data["SyncConfigurations"]
            )
        )
    else:
        out["sync_configurations"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
