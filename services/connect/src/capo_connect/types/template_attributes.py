"""Generated from Smithy shape ``com.amazonaws.connect#TemplateAttributes``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.attributes
    import capo_connect.types.customer_profile_attributes_serialized


class TemplateAttributes(TypedDict, closed=True):
    custom_attributes: NotRequired["capo_connect.types.attributes.Attributes"]
    """<p>An object that specifies the custom attributes values to use for variables in the message template. This object contains different categories of key-value pairs. Each key defines a variable or placeholder in the message template. </p>"""
    customer_profile_attributes: NotRequired[
        "capo_connect.types.customer_profile_attributes_serialized.CustomerProfileAttributesSerialized"
    ]
    """<p>An object that specifies the customer profile attributes values to use for variables in the message template. This object contains different categories of key-value pairs. Each key defines a variable or placeholder in the message template. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TemplateAttributes) -> dict:
    out: dict = {}
    if "custom_attributes" in value:
        import capo_connect.types.attributes

        out["CustomAttributes"] = capo_connect.types.attributes._serialize_json(
            value["custom_attributes"]
        )
    if "customer_profile_attributes" in value:
        out["CustomerProfileAttributes"] = value["customer_profile_attributes"]
    return out
