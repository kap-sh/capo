"""Generated from Smithy shape ``com.amazonaws.customerprofiles#ObjectTypeField``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.field_content_type
    import capo_customer_profiles.types.text


class ObjectTypeField(TypedDict, closed=True):
    source: NotRequired["capo_customer_profiles.types.text.text"]
    """<p>A field of a ProfileObject. For example: _source.FirstName, where “_source” is a ProfileObjectType of a Zendesk user and “FirstName” is a field in that ObjectType.</p>"""
    target: NotRequired["capo_customer_profiles.types.text.text"]
    """<p>The location of the data in the standard ProfileObject model. For example: _profile.Address.PostalCode. Do not include sensitive or personally identifiable information (PII) in the target field name.</p>"""
    content_type: NotRequired[
        "capo_customer_profiles.types.field_content_type.FieldContentType"
    ]
    """<p>The content type of the field. Used for determining equality when searching.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ObjectTypeField) -> dict:
    out: dict = {}
    if "source" in value:
        out["Source"] = value["source"]
    if "target" in value:
        out["Target"] = value["target"]
    if "content_type" in value:
        import capo_customer_profiles.types.field_content_type

        out["ContentType"] = (
            capo_customer_profiles.types.field_content_type._serialize_json(
                value["content_type"]
            )
        )
    return out


def _deserialize_json(data: dict) -> ObjectTypeField:
    out: ObjectTypeField = {}  # type: ignore[typeddict-item]
    if data.get("Source") is not None:
        out["source"] = data["Source"]
    if data.get("Target") is not None:
        out["target"] = data["Target"]
    if data.get("ContentType") is not None:
        import capo_customer_profiles.types.field_content_type

        out["content_type"] = (
            capo_customer_profiles.types.field_content_type._deserialize_json(
                data["ContentType"]
            )
        )
    return out
