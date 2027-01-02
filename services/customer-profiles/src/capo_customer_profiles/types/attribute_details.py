"""Generated from Smithy shape ``com.amazonaws.customerprofiles#AttributeDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.attribute_list
    import capo_customer_profiles.types.string1_to255


class AttributeDetails(TypedDict, closed=True):
    attributes: "capo_customer_profiles.types.attribute_list.AttributeList"
    """<p>A list of attribute items specified in the mathematical expression.</p>"""
    expression: "capo_customer_profiles.types.string1_to255.string1To255"
    r"""<p>Mathematical expression that is performed on attribute items provided in the attribute list. Each element in the expression should follow the structure of \"{ObjectTypeName.AttributeName}\".</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AttributeDetails) -> dict:
    out: dict = {}
    import capo_customer_profiles.types.attribute_list

    out["Attributes"] = capo_customer_profiles.types.attribute_list._serialize_json(
        value["attributes"]
    )
    out["Expression"] = value["expression"]
    return out


def _deserialize_json(data: dict) -> AttributeDetails:
    out: AttributeDetails = {}  # type: ignore[typeddict-item]
    if data.get("Attributes") is not None:
        import capo_customer_profiles.types.attribute_list

        out["attributes"] = (
            capo_customer_profiles.types.attribute_list._deserialize_json(
                data["Attributes"]
            )
        )
    else:
        out["attributes"] = []
    if data.get("Expression") is not None:
        out["expression"] = data["Expression"]
    else:
        out["expression"] = ""
    return out
