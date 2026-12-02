"""Generated from Smithy shape ``com.amazonaws.workspaces#BatchGetAgenticContextMetadataResult``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.agentic_context_error_list
    import capo_workspaces.types.agentic_context_metadata_list


class BatchGetAgenticContextMetadataResult(TypedDict, closed=True):
    agentic_context_metadata: (
        "capo_workspaces.types.agentic_context_metadata_list.AgenticContextMetadataList"
    )
    """<p>The agentic context metadata.</p>"""
    errors: "capo_workspaces.types.agentic_context_error_list.AgenticContextErrorList"
    """<p>The identifiers that the service couldn't return, with the reason for each.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: BatchGetAgenticContextMetadataResult) -> dict:
    out: dict = {}
    import capo_workspaces.types.agentic_context_metadata_list

    out["AgenticContextMetadata"] = (
        capo_workspaces.types.agentic_context_metadata_list.serialize_aws_json_1_1(
            value["agentic_context_metadata"]
        )
    )
    import capo_workspaces.types.agentic_context_error_list

    out["Errors"] = (
        capo_workspaces.types.agentic_context_error_list.serialize_aws_json_1_1(
            value["errors"]
        )
    )
    return out


def deserialize_aws_json_1_1(data: dict) -> BatchGetAgenticContextMetadataResult:
    out: BatchGetAgenticContextMetadataResult = {}  # type: ignore[typeddict-item]
    if data.get("AgenticContextMetadata") is not None:
        import capo_workspaces.types.agentic_context_metadata_list

        out["agentic_context_metadata"] = (
            capo_workspaces.types.agentic_context_metadata_list.deserialize_aws_json_1_1(
                data["AgenticContextMetadata"]
            )
        )
    else:
        out["agentic_context_metadata"] = []
    if data.get("Errors") is not None:
        import capo_workspaces.types.agentic_context_error_list

        out["errors"] = (
            capo_workspaces.types.agentic_context_error_list.deserialize_aws_json_1_1(
                data["Errors"]
            )
        )
    else:
        out["errors"] = []
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: BatchGetAgenticContextMetadataResult) -> dict:
    out: dict = {}
    import capo_workspaces.types.agentic_context_metadata_list

    out["AgenticContextMetadata"] = (
        capo_workspaces.types.agentic_context_metadata_list.serialize_cbor(
            value["agentic_context_metadata"]
        )
    )
    import capo_workspaces.types.agentic_context_error_list

    out["Errors"] = capo_workspaces.types.agentic_context_error_list.serialize_cbor(
        value["errors"]
    )
    return out


def deserialize_cbor(data: dict) -> BatchGetAgenticContextMetadataResult:
    out: BatchGetAgenticContextMetadataResult = {}  # type: ignore[typeddict-item]
    if data.get("AgenticContextMetadata") is not None:
        import capo_workspaces.types.agentic_context_metadata_list

        out["agentic_context_metadata"] = (
            capo_workspaces.types.agentic_context_metadata_list.deserialize_cbor(
                data["AgenticContextMetadata"]
            )
        )
    else:
        out["agentic_context_metadata"] = []
    if data.get("Errors") is not None:
        import capo_workspaces.types.agentic_context_error_list

        out["errors"] = (
            capo_workspaces.types.agentic_context_error_list.deserialize_cbor(
                data["Errors"]
            )
        )
    else:
        out["errors"] = []
    return out
