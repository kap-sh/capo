"""Generated from Smithy shape ``com.amazonaws.endusermessaging#UpdateBrandProfileAttributeInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_endusermessaging.types.brand_profile_attribute_category
    import capo_endusermessaging.types.brand_profile_attribute_description
    import capo_endusermessaging.types.brand_profile_attribute_name
    import capo_endusermessaging.types.brand_profile_attribute_value
    import capo_endusermessaging.types.brand_profile_id_or_arn


class UpdateBrandProfileAttributeInput(TypedDict, closed=True):
    brand_profile_id: (
        "capo_endusermessaging.types.brand_profile_id_or_arn.BrandProfileIdOrArn"
    )
    """<p>The unique identifier of the brand profile. You can specify either the bare ID or the full Amazon Resource Name (ARN).</p>"""
    attribute_name: "capo_endusermessaging.types.brand_profile_attribute_name.BrandProfileAttributeName"
    """<p>The name of the brand profile attribute. The name is unique within a brand profile.</p>"""
    attribute_value: NotRequired[
        "capo_endusermessaging.types.brand_profile_attribute_value.BrandProfileAttributeValue"
    ]
    """<p>The text value of the attribute. This value applies to attributes of type TEXT.</p>"""
    attachment_body: NotRequired["bytes"]
    """<p>The binary content for an attribute of type IMAGE or DOCUMENT. The content is base64-encoded when it is sent over the wire.</p>"""
    description: NotRequired[
        "capo_endusermessaging.types.brand_profile_attribute_description.BrandProfileAttributeDescription"
    ]
    """<p>A description of the attribute.</p>"""
    category: NotRequired[
        "capo_endusermessaging.types.brand_profile_attribute_category.BrandProfileAttributeCategory"
    ]
    """<p>The category of the attribute.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateBrandProfileAttributeInput) -> dict:
    out: dict = {}
    if "attribute_value" in value:
        out["attributeValue"] = value["attribute_value"]
    if "attachment_body" in value:
        import capo_endusermessaging.types._prelude.blob

        out["attachmentBody"] = (
            capo_endusermessaging.types._prelude.blob._serialize_json(
                value["attachment_body"]
            )
        )
    if "description" in value:
        out["description"] = value["description"]
    if "category" in value:
        out["category"] = value["category"]
    return out


def _redact_sensitive(value: UpdateBrandProfileAttributeInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "attribute_name" in value:
        out["attribute_name"] = "*** Sensitive Data Redacted ***"
    if "attribute_value" in value:
        out["attribute_value"] = "*** Sensitive Data Redacted ***"
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    return out
