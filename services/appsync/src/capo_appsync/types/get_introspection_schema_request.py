"""Generated from Smithy shape ``com.amazonaws.appsync#GetIntrospectionSchemaRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appsync.types.boolean_value
    import capo_appsync.types.output_type
    import capo_appsync.types.string


class GetIntrospectionSchemaRequest(TypedDict, closed=True):
    api_id: "capo_appsync.types.string.String"
    """<p>The API ID.</p>"""
    format: "capo_appsync.types.output_type.OutputType"
    """<p>The schema format: SDL or JSON.</p>"""
    include_directives: NotRequired["capo_appsync.types.boolean_value.BooleanValue"]
    """<p>A flag that specifies whether the schema introspection should contain directives.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetIntrospectionSchemaRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetIntrospectionSchemaRequest:
    out: GetIntrospectionSchemaRequest = {}  # type: ignore[typeddict-item]
    if data.get("apiId") is not None:
        out["api_id"] = data["apiId"]
    else:
        out["api_id"] = ""
    if data.get("format") is not None:
        import capo_appsync.types.output_type

        out["format"] = capo_appsync.types.output_type.deserialize_json(data["format"])
    else:
        import typing

        out["format"] = typing.cast("capo_appsync.types.output_type.OutputType", "")
    if data.get("includeDirectives") is not None:
        out["include_directives"] = data["includeDirectives"]
    return out
