"""Generated from Smithy shape ``com.amazonaws.appmesh#HttpQueryParameters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_app_mesh.types.http_query_parameter

HttpQueryParameters: TypeAlias = list[
    "capo_app_mesh.types.http_query_parameter.HttpQueryParameter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: HttpQueryParameters) -> list:
    import capo_app_mesh.types.http_query_parameter

    out: list = []
    for item in value:
        out.append(capo_app_mesh.types.http_query_parameter._serialize_json(item))
    return out


def _deserialize_json(data: list) -> HttpQueryParameters:
    import capo_app_mesh.types.http_query_parameter

    out: HttpQueryParameters = []
    for item in data:
        if item is None:
            continue
        out.append(capo_app_mesh.types.http_query_parameter._deserialize_json(item))
    return out
