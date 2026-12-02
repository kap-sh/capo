"""Generated from Smithy shape ``com.amazonaws.workspaces#ListAgenticConnectorsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.agentic_connector_activation_status
    import capo_workspaces.types.limit
    import capo_workspaces.types.pagination_token


class ListAgenticConnectorsRequest(TypedDict, closed=True):
    activation_status: NotRequired[
        "capo_workspaces.types.agentic_connector_activation_status.AgenticConnectorActivationStatus"
    ]
    """<p>If you specify this field, the operation returns only connectors with this activation status. Omit it to return connectors in every status.</p>"""
    max_results: NotRequired["capo_workspaces.types.limit.Limit"]
    """<p>The maximum number of items to return. Valid range: 1–25. The default is 25.</p>"""
    next_token: NotRequired["capo_workspaces.types.pagination_token.PaginationToken"]
    """<p>If you received a <code>NextToken</code> from a previous call that was paginated, provide this token to receive the next set of results.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ListAgenticConnectorsRequest) -> dict:
    out: dict = {}
    if "activation_status" in value:
        import capo_workspaces.types.agentic_connector_activation_status

        out["ActivationStatus"] = (
            capo_workspaces.types.agentic_connector_activation_status.serialize_aws_json_1_1(
                value["activation_status"]
            )
        )
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_aws_json_1_1(data: dict) -> ListAgenticConnectorsRequest:
    out: ListAgenticConnectorsRequest = {}  # type: ignore[typeddict-item]
    if data.get("ActivationStatus") is not None:
        import capo_workspaces.types.agentic_connector_activation_status

        out["activation_status"] = (
            capo_workspaces.types.agentic_connector_activation_status.deserialize_aws_json_1_1(
                data["ActivationStatus"]
            )
        )
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListAgenticConnectorsRequest) -> dict:
    out: dict = {}
    if "activation_status" in value:
        import capo_workspaces.types.agentic_connector_activation_status

        out["ActivationStatus"] = (
            capo_workspaces.types.agentic_connector_activation_status.serialize_cbor(
                value["activation_status"]
            )
        )
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_cbor(data: dict) -> ListAgenticConnectorsRequest:
    out: ListAgenticConnectorsRequest = {}  # type: ignore[typeddict-item]
    if data.get("ActivationStatus") is not None:
        import capo_workspaces.types.agentic_connector_activation_status

        out["activation_status"] = (
            capo_workspaces.types.agentic_connector_activation_status.deserialize_cbor(
                data["ActivationStatus"]
            )
        )
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
