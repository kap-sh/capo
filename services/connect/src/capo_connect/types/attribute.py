"""Generated from Smithy shape ``com.amazonaws.connect#Attribute``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.instance_attribute_type
    import capo_connect.types.instance_attribute_value


class Attribute(TypedDict, closed=True):
    attribute_type: NotRequired[
        "capo_connect.types.instance_attribute_type.InstanceAttributeType"
    ]
    """<p>The type of attribute.</p>"""
    value: NotRequired[
        "capo_connect.types.instance_attribute_value.InstanceAttributeValue"
    ]
    """<p>The value of the attribute.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Attribute:
    out: Attribute = {}  # type: ignore[typeddict-item]
    if data.get("AttributeType") is not None:
        import capo_connect.types.instance_attribute_type

        out["attribute_type"] = (
            capo_connect.types.instance_attribute_type._deserialize_json(
                data["AttributeType"]
            )
        )
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    return out
