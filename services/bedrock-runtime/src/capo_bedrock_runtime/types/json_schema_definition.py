"""Generated from Smithy shape ``com.amazonaws.bedrockruntime#JsonSchemaDefinition``."""

from typing_extensions import NotRequired, TypedDict


class JsonSchemaDefinition(TypedDict, closed=True):
    schema: "str"
    """<p> The JSON schema to constrain the model's output. For more information, see <a href="https://json-schema.org/understanding-json-schema/reference">JSON Schema Reference</a>. </p>"""
    name: NotRequired["str"]
    """<p> The name of the JSON schema. </p>"""
    description: NotRequired["str"]
    """<p> A description of the JSON schema. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: JsonSchemaDefinition) -> dict:
    out: dict = {}
    out["schema"] = value["schema"]
    if "name" in value:
        out["name"] = value["name"]
    if "description" in value:
        out["description"] = value["description"]
    return out
