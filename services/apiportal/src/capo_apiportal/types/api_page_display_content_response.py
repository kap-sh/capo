"""Generated from Smithy shape ``com.amazonaws.apiportal#ApiPageDisplayContentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.api_endpoint
    import capo_apiportal.types.api_page_body
    import capo_apiportal.types.operation_name


class ApiPageDisplayContentResponse(TypedDict, closed=True):
    operation_name: NotRequired["capo_apiportal.types.operation_name.OperationName"]
    """The operation name shown as the page title."""
    api_url: "capo_apiportal.types.api_endpoint.ApiEndpoint"
    """The invoke URL shown on the page and used by Try-It."""
    body: NotRequired["capo_apiportal.types.api_page_body.ApiPageBody"]
    """The Markdown body of the page. Absent while the page is `IN_PROGRESS`."""


# --- restJson1 ser/de ---
def serialize_json(value: ApiPageDisplayContentResponse) -> dict:
    out: dict = {}
    if "operation_name" in value:
        out["operationName"] = value["operation_name"]
    out["apiUrl"] = value["api_url"]
    if "body" in value:
        out["body"] = value["body"]
    return out


def deserialize_json(data: dict) -> ApiPageDisplayContentResponse:
    out: ApiPageDisplayContentResponse = {}  # type: ignore[typeddict-item]
    if data.get("operationName") is not None:
        out["operation_name"] = data["operationName"]
    if data.get("apiUrl") is not None:
        out["api_url"] = data["apiUrl"]
    else:
        out["api_url"] = ""
    if data.get("body") is not None:
        out["body"] = data["body"]
    return out
