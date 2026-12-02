"""Generated from Smithy shape ``com.amazonaws.assurance#ActionCallDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.api_action_name
    import capo_assurance.types.service_endpoint_name


class ActionCallDetail(TypedDict, closed=True):
    service: "capo_assurance.types.service_endpoint_name.ServiceEndpointName"
    """<p>The endpoint name of the AWS service, such as <code>dynamodb.amazonaws.com</code>.</p>"""
    api: "capo_assurance.types.api_action_name.ApiActionName"
    """<p>The name of the API action, such as <code>PutItem</code>.</p>"""
    success_count: "int"
    """<p>The number of calls to the API action that succeeded.</p>"""
    failure_count: "int"
    """<p>The number of calls to the API action that failed.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ActionCallDetail) -> dict:
    out: dict = {}
    out["service"] = value["service"]
    out["api"] = value["api"]
    out["successCount"] = value["success_count"]
    out["failureCount"] = value["failure_count"]
    return out


def deserialize_cbor(data: dict) -> ActionCallDetail:
    out: ActionCallDetail = {}  # type: ignore[typeddict-item]
    if data.get("service") is not None:
        out["service"] = data["service"]
    else:
        out["service"] = ""
    if data.get("api") is not None:
        out["api"] = data["api"]
    else:
        out["api"] = ""
    if data.get("successCount") is not None:
        out["success_count"] = data["successCount"]
    else:
        out["success_count"] = 0
    if data.get("failureCount") is not None:
        out["failure_count"] = data["failureCount"]
    else:
        out["failure_count"] = 0
    return out
