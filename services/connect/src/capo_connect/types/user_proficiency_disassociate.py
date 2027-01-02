"""Generated from Smithy shape ``com.amazonaws.connect#UserProficiencyDisassociate``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connect.types.predefined_attribute_name
    import capo_connect.types.predefined_attribute_string_value


class UserProficiencyDisassociate(TypedDict, closed=True):
    attribute_name: (
        "capo_connect.types.predefined_attribute_name.PredefinedAttributeName"
    )
    """<p>The name of user's proficiency.</p>"""
    attribute_value: "capo_connect.types.predefined_attribute_string_value.PredefinedAttributeStringValue"
    """<p>The value of user's proficiency.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UserProficiencyDisassociate) -> dict:
    out: dict = {}
    out["AttributeName"] = value["attribute_name"]
    out["AttributeValue"] = value["attribute_value"]
    return out
