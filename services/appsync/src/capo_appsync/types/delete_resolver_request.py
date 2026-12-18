"""Generated from Smithy shape ``com.amazonaws.appsync#DeleteResolverRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appsync.types.resource_name
    import capo_appsync.types.string


class DeleteResolverRequest(TypedDict, closed=True):
    api_id: "capo_appsync.types.string.String"
    """<p>The API ID.</p>"""
    type_name: "capo_appsync.types.resource_name.ResourceName"
    """<p>The name of the resolver type.</p>"""
    field_name: "capo_appsync.types.resource_name.ResourceName"
    """<p>The resolver field name.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteResolverRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteResolverRequest:
    out: DeleteResolverRequest = {}  # type: ignore[typeddict-item]
    if data.get("apiId") is not None:
        out["api_id"] = data["apiId"]
    else:
        out["api_id"] = ""
    if data.get("typeName") is not None:
        out["type_name"] = data["typeName"]
    else:
        out["type_name"] = ""
    if data.get("fieldName") is not None:
        out["field_name"] = data["fieldName"]
    else:
        out["field_name"] = ""
    return out
