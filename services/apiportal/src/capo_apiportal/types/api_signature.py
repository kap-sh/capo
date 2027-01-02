"""Generated from Smithy shape ``com.amazonaws.apiportal#ApiSignature``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.http_method
    import capo_apiportal.types.resource_arn


class ApiSignature(TypedDict, closed=True):
    resource_arn: "capo_apiportal.types.resource_arn.ResourceArn"
    """The ARN of the resource that serves the API."""
    method: "capo_apiportal.types.http_method.HttpMethod"
    """The HTTP method of the API."""
    hostname: "str"
    """The host name the API is served on."""
    port: "int"
    """The port the API listens on, from 0 to 65535."""
    path: "str"
    """The request path of the API."""


# --- restJson1 ser/de ---
def _serialize_json(value: ApiSignature) -> dict:
    out: dict = {}
    out["resourceArn"] = value["resource_arn"]
    import capo_apiportal.types.http_method

    out["method"] = capo_apiportal.types.http_method._serialize_json(value["method"])
    out["hostname"] = value["hostname"]
    out["port"] = value["port"]
    out["path"] = value["path"]
    return out


def _deserialize_json(data: dict) -> ApiSignature:
    out: ApiSignature = {}  # type: ignore[typeddict-item]
    if data.get("resourceArn") is not None:
        out["resource_arn"] = data["resourceArn"]
    else:
        out["resource_arn"] = ""
    if data.get("method") is not None:
        import capo_apiportal.types.http_method

        out["method"] = capo_apiportal.types.http_method._deserialize_json(
            data["method"]
        )
    else:
        import typing

        out["method"] = typing.cast("capo_apiportal.types.http_method.HttpMethod", "")
    if data.get("hostname") is not None:
        out["hostname"] = data["hostname"]
    else:
        out["hostname"] = ""
    if data.get("port") is not None:
        out["port"] = data["port"]
    else:
        out["port"] = 0
    if data.get("path") is not None:
        out["path"] = data["path"]
    else:
        out["path"] = ""
    return out
