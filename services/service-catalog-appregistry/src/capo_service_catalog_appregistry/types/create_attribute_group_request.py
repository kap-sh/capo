"""Generated from Smithy shape ``com.amazonaws.servicecatalogappregistry#CreateAttributeGroupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_catalog_appregistry.types.attributes
    import capo_service_catalog_appregistry.types.client_token
    import capo_service_catalog_appregistry.types.description
    import capo_service_catalog_appregistry.types.name
    import capo_service_catalog_appregistry.types.tags


class CreateAttributeGroupRequest(TypedDict, closed=True):
    name: "capo_service_catalog_appregistry.types.name.Name"
    """<p>The name of the attribute group.</p>"""
    description: NotRequired[
        "capo_service_catalog_appregistry.types.description.Description"
    ]
    """<p>The description of the attribute group that the user provides.</p>"""
    attributes: "capo_service_catalog_appregistry.types.attributes.Attributes"
    """<p>A JSON string in the form of nested key-value pairs that represent the attributes in the group and describes an application and its components.</p>"""
    tags: NotRequired["capo_service_catalog_appregistry.types.tags.Tags"]
    """<p>Key-value pairs you can use to associate with the attribute group.</p>"""
    client_token: "capo_service_catalog_appregistry.types.client_token.ClientToken"
    """<p>A unique identifier that you provide to ensure idempotency. If you retry a request that completed successfully using the same client token and the same parameters, the retry succeeds without performing any further actions. If you retry a successful request using the same client token, but one or more of the parameters are different, the retry fails.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateAttributeGroupRequest) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    out["attributes"] = value["attributes"]
    if "tags" in value:
        import capo_service_catalog_appregistry.types.tags

        out["tags"] = capo_service_catalog_appregistry.types.tags._serialize_json(
            value["tags"]
        )
    out["clientToken"] = value["client_token"]
    return out
