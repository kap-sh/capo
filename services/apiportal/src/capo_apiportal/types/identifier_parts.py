"""Generated from Smithy shape ``com.amazonaws.apiportal#IdentifierParts``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.method
    import capo_apiportal.types.path
    import capo_apiportal.types.resource_arn


class IdentifierParts(TypedDict, closed=True):
    path: "capo_apiportal.types.path.Path"
    """The request path of the API."""
    method: "capo_apiportal.types.method.Method"
    """The HTTP method of the API."""
    resource_arn: "capo_apiportal.types.resource_arn.ResourceArn"
    """The ARN of the resource that serves the API."""


# --- restJson1 ser/de ---
def serialize_json(value: IdentifierParts) -> dict:
    out: dict = {}
    out["path"] = value["path"]
    out["method"] = value["method"]
    out["resourceArn"] = value["resource_arn"]
    return out


def deserialize_json(data: dict) -> IdentifierParts:
    out: IdentifierParts = {}  # type: ignore[typeddict-item]
    if data.get("path") is not None:
        out["path"] = data["path"]
    else:
        out["path"] = ""
    if data.get("method") is not None:
        out["method"] = data["method"]
    else:
        out["method"] = ""
    if data.get("resourceArn") is not None:
        out["resource_arn"] = data["resourceArn"]
    else:
        out["resource_arn"] = ""
    return out
