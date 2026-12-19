"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#ApiEndpointSchemaType``."""

from typing import Literal, TypeAlias, cast

"""<p>The type of endpoint schema.</p> <dl> <dt>OPEN_API</dt> <dd> <p>An OpenAPI specification.</p> </dd> <dt>SMITHY_AST</dt> <dd> <p>A Smithy AST specification.</p> </dd> </dl>"""
ApiEndpointSchemaType: TypeAlias = Literal[
    "OPEN_API",
    "SMITHY_AST",
]


# --- restJson1 ser/de ---
def serialize_json(value: ApiEndpointSchemaType) -> str:
    return value


def deserialize_json(data: str) -> ApiEndpointSchemaType:
    return cast(ApiEndpointSchemaType, data)
