"""Generated from Smithy shape ``com.amazonaws.workspaces#BatchGetAgenticConnectorRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.agentic_connector_lookup_id_list


class BatchGetAgenticConnectorRequest(TypedDict, closed=True):
    agentic_connector_ids: "capo_workspaces.types.agentic_connector_lookup_id_list.AgenticConnectorLookupIdList"
    """<p>The identifiers of the connectors to describe. If you specify an identifier more than once, the response includes it only once.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BatchGetAgenticConnectorRequest) -> dict:
    out: dict = {}
    import capo_workspaces.types.agentic_connector_lookup_id_list

    out["AgenticConnectorIds"] = (
        capo_workspaces.types.agentic_connector_lookup_id_list._serialize_aws_json_1_1(
            value["agentic_connector_ids"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: BatchGetAgenticConnectorRequest) -> dict:
    out: dict = {}
    import capo_workspaces.types.agentic_connector_lookup_id_list

    out["AgenticConnectorIds"] = (
        capo_workspaces.types.agentic_connector_lookup_id_list._serialize_cbor(
            value["agentic_connector_ids"]
        )
    )
    return out
