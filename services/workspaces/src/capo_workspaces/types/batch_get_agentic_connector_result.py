"""Generated from Smithy shape ``com.amazonaws.workspaces#BatchGetAgenticConnectorResult``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.agentic_connector_detail_list
    import capo_workspaces.types.agentic_connector_error_list


class BatchGetAgenticConnectorResult(TypedDict, closed=True):
    connectors: (
        "capo_workspaces.types.agentic_connector_detail_list.AgenticConnectorDetailList"
    )
    """<p>The connectors.</p>"""
    errors: (
        "capo_workspaces.types.agentic_connector_error_list.AgenticConnectorErrorList"
    )
    """<p>The identifiers that the service couldn't return, with the reason for each.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: BatchGetAgenticConnectorResult) -> dict:
    out: dict = {}
    import capo_workspaces.types.agentic_connector_detail_list

    out["Connectors"] = (
        capo_workspaces.types.agentic_connector_detail_list.serialize_aws_json_1_1(
            value["connectors"]
        )
    )
    import capo_workspaces.types.agentic_connector_error_list

    out["Errors"] = (
        capo_workspaces.types.agentic_connector_error_list.serialize_aws_json_1_1(
            value["errors"]
        )
    )
    return out


def deserialize_aws_json_1_1(data: dict) -> BatchGetAgenticConnectorResult:
    out: BatchGetAgenticConnectorResult = {}  # type: ignore[typeddict-item]
    if data.get("Connectors") is not None:
        import capo_workspaces.types.agentic_connector_detail_list

        out["connectors"] = (
            capo_workspaces.types.agentic_connector_detail_list.deserialize_aws_json_1_1(
                data["Connectors"]
            )
        )
    else:
        out["connectors"] = []
    if data.get("Errors") is not None:
        import capo_workspaces.types.agentic_connector_error_list

        out["errors"] = (
            capo_workspaces.types.agentic_connector_error_list.deserialize_aws_json_1_1(
                data["Errors"]
            )
        )
    else:
        out["errors"] = []
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: BatchGetAgenticConnectorResult) -> dict:
    out: dict = {}
    import capo_workspaces.types.agentic_connector_detail_list

    out["Connectors"] = (
        capo_workspaces.types.agentic_connector_detail_list.serialize_cbor(
            value["connectors"]
        )
    )
    import capo_workspaces.types.agentic_connector_error_list

    out["Errors"] = capo_workspaces.types.agentic_connector_error_list.serialize_cbor(
        value["errors"]
    )
    return out


def deserialize_cbor(data: dict) -> BatchGetAgenticConnectorResult:
    out: BatchGetAgenticConnectorResult = {}  # type: ignore[typeddict-item]
    if data.get("Connectors") is not None:
        import capo_workspaces.types.agentic_connector_detail_list

        out["connectors"] = (
            capo_workspaces.types.agentic_connector_detail_list.deserialize_cbor(
                data["Connectors"]
            )
        )
    else:
        out["connectors"] = []
    if data.get("Errors") is not None:
        import capo_workspaces.types.agentic_connector_error_list

        out["errors"] = (
            capo_workspaces.types.agentic_connector_error_list.deserialize_cbor(
                data["Errors"]
            )
        )
    else:
        out["errors"] = []
    return out
