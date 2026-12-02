"""Generated from Smithy shape ``com.amazonaws.apiportal#DisplayContentOverrides``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.api_endpoint
    import capo_apiportal.types.api_page_body
    import capo_apiportal.types.operation_name


class DisplayContentOverrides(TypedDict, closed=True):
    operation_name: NotRequired["capo_apiportal.types.operation_name.OperationName"]
    """The operation name shown as the page title, from 1 to 255 characters."""
    api_url: NotRequired["capo_apiportal.types.api_endpoint.ApiEndpoint"]
    """The invoke URL shown on the page and used for Try-It and the portal's allowed-domain list: http(s)://host[:port][/path], with no whitespace, quotes or angle brackets. On this request member only, as ApiEndpoint is also returned in responses."""
    body: NotRequired["capo_apiportal.types.api_page_body.ApiPageBody"]
    """The Markdown body of the page, from 1 to 32,768 characters."""


# --- restJson1 ser/de ---
def serialize_json(value: DisplayContentOverrides) -> dict:
    out: dict = {}
    if "operation_name" in value:
        out["operationName"] = value["operation_name"]
    if "api_url" in value:
        out["apiUrl"] = value["api_url"]
    if "body" in value:
        out["body"] = value["body"]
    return out


def deserialize_json(data: dict) -> DisplayContentOverrides:
    out: DisplayContentOverrides = {}  # type: ignore[typeddict-item]
    if data.get("operationName") is not None:
        out["operation_name"] = data["operationName"]
    if data.get("apiUrl") is not None:
        out["api_url"] = data["apiUrl"]
    if data.get("body") is not None:
        out["body"] = data["body"]
    return out
