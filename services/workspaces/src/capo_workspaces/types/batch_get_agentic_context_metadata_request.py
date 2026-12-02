"""Generated from Smithy shape ``com.amazonaws.workspaces#BatchGetAgenticContextMetadataRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.agentic_context_lookup_id_list


class BatchGetAgenticContextMetadataRequest(TypedDict, closed=True):
    agentic_context_ids: "capo_workspaces.types.agentic_context_lookup_id_list.AgenticContextLookupIdList"
    """<p>The identifiers of the contexts to describe. If you specify an identifier more than once, the response includes it only once.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: BatchGetAgenticContextMetadataRequest) -> dict:
    out: dict = {}
    import capo_workspaces.types.agentic_context_lookup_id_list

    out["AgenticContextIds"] = (
        capo_workspaces.types.agentic_context_lookup_id_list.serialize_aws_json_1_1(
            value["agentic_context_ids"]
        )
    )
    return out


def deserialize_aws_json_1_1(data: dict) -> BatchGetAgenticContextMetadataRequest:
    out: BatchGetAgenticContextMetadataRequest = {}  # type: ignore[typeddict-item]
    if data.get("AgenticContextIds") is not None:
        import capo_workspaces.types.agentic_context_lookup_id_list

        out["agentic_context_ids"] = (
            capo_workspaces.types.agentic_context_lookup_id_list.deserialize_aws_json_1_1(
                data["AgenticContextIds"]
            )
        )
    else:
        out["agentic_context_ids"] = []
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: BatchGetAgenticContextMetadataRequest) -> dict:
    out: dict = {}
    import capo_workspaces.types.agentic_context_lookup_id_list

    out["AgenticContextIds"] = (
        capo_workspaces.types.agentic_context_lookup_id_list.serialize_cbor(
            value["agentic_context_ids"]
        )
    )
    return out


def deserialize_cbor(data: dict) -> BatchGetAgenticContextMetadataRequest:
    out: BatchGetAgenticContextMetadataRequest = {}  # type: ignore[typeddict-item]
    if data.get("AgenticContextIds") is not None:
        import capo_workspaces.types.agentic_context_lookup_id_list

        out["agentic_context_ids"] = (
            capo_workspaces.types.agentic_context_lookup_id_list.deserialize_cbor(
                data["AgenticContextIds"]
            )
        )
    else:
        out["agentic_context_ids"] = []
    return out
