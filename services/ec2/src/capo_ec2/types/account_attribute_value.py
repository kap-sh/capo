"""Generated from Smithy shape ``com.amazonaws.ec2#AccountAttributeValue``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string


class AccountAttributeValue(TypedDict, closed=True):
    attribute_value: NotRequired["capo_ec2.types.string.String"]
    """<p>The value of the attribute.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> AccountAttributeValue:
    out: AccountAttributeValue = {}  # type: ignore[typeddict-item]
    child_attribute_value = el.find("attributeValue")
    if child_attribute_value is not None:
        out["attribute_value"] = str(child_attribute_value.text or "")
    return out
