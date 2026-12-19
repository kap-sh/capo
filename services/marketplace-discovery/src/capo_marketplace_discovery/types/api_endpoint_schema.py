"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#ApiEndpointSchema``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.api_endpoint_schema_type
    import capo_marketplace_discovery.types.url


class ApiEndpointSchema(TypedDict, closed=True):
    endpoint_schema_type: "capo_marketplace_discovery.types.api_endpoint_schema_type.ApiEndpointSchemaType"
    """<p>The schema type.</p>"""
    schema_url: "capo_marketplace_discovery.types.url.URL"
    """<p>The URL of the schema.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ApiEndpointSchema) -> dict:
    out: dict = {}
    import capo_marketplace_discovery.types.api_endpoint_schema_type

    out["endpointSchemaType"] = (
        capo_marketplace_discovery.types.api_endpoint_schema_type.serialize_json(
            value["endpoint_schema_type"]
        )
    )
    out["schemaUrl"] = value["schema_url"]
    return out


def deserialize_json(data: dict) -> ApiEndpointSchema:
    out: ApiEndpointSchema = {}  # type: ignore[typeddict-item]
    if data.get("endpointSchemaType") is not None:
        import capo_marketplace_discovery.types.api_endpoint_schema_type

        out["endpoint_schema_type"] = (
            capo_marketplace_discovery.types.api_endpoint_schema_type.deserialize_json(
                data["endpointSchemaType"]
            )
        )
    else:
        import typing

        out["endpoint_schema_type"] = typing.cast(
            "capo_marketplace_discovery.types.api_endpoint_schema_type.ApiEndpointSchemaType",
            "",
        )
    if data.get("schemaUrl") is not None:
        out["schema_url"] = data["schemaUrl"]
    else:
        out["schema_url"] = ""
    return out
