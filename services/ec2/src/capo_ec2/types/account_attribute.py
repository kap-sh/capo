"""Generated from Smithy shape ``com.amazonaws.ec2#AccountAttribute``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.account_attribute_value_list
    import capo_ec2.types.string


class AccountAttribute(TypedDict, closed=True):
    attribute_name: NotRequired["capo_ec2.types.string.String"]
    """<p>The name of the account attribute.</p>"""
    attribute_values: NotRequired[
        "capo_ec2.types.account_attribute_value_list.AccountAttributeValueList"
    ]
    """<p>The values for the account attribute.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> AccountAttribute:
    out: AccountAttribute = {}  # type: ignore[typeddict-item]
    child_attribute_name = el.find("attributeName")
    if child_attribute_name is not None:
        out["attribute_name"] = str(child_attribute_name.text or "")
    child_attribute_values = el.find("attributeValueSet")
    if child_attribute_values is not None:
        import capo_ec2.types.account_attribute_value_list

        out["attribute_values"] = (
            capo_ec2.types.account_attribute_value_list._deserialize_ec2_query(
                child_attribute_values
            )
        )
    return out
