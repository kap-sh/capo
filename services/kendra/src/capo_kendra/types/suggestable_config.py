"""Generated from Smithy shape ``com.amazonaws.kendra#SuggestableConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kendra.types.document_attribute_key
    import capo_kendra.types.object_boolean


class SuggestableConfig(TypedDict, closed=True):
    attribute_name: NotRequired[
        "capo_kendra.types.document_attribute_key.DocumentAttributeKey"
    ]
    """<p>The name of the document field/attribute.</p>"""
    suggestable: NotRequired["capo_kendra.types.object_boolean.ObjectBoolean"]
    """<p> <code>TRUE</code> means the document field/attribute is suggestible, so the contents within the field can be used for query suggestions.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SuggestableConfig) -> dict:
    out: dict = {}
    if "attribute_name" in value:
        out["AttributeName"] = value["attribute_name"]
    if "suggestable" in value:
        out["Suggestable"] = value["suggestable"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> SuggestableConfig:
    out: SuggestableConfig = {}  # type: ignore[typeddict-item]
    if data.get("AttributeName") is not None:
        out["attribute_name"] = data["AttributeName"]
    if data.get("Suggestable") is not None:
        out["suggestable"] = data["Suggestable"]
    return out
