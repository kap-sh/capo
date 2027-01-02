"""Generated from Smithy shape ``com.amazonaws.ec2#TransitGatewayPolicyRuleMetaData``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string


class TransitGatewayPolicyRuleMetaData(TypedDict, closed=True):
    meta_data_key: NotRequired["capo_ec2.types.string.String"]
    """<p>The key name for the transit gateway policy rule meta data tag.</p>"""
    meta_data_value: NotRequired["capo_ec2.types.string.String"]
    """<p>The value of the key for the transit gateway policy rule meta data tag.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> TransitGatewayPolicyRuleMetaData:
    out: TransitGatewayPolicyRuleMetaData = {}  # type: ignore[typeddict-item]
    child_meta_data_key = el.find("metaDataKey")
    if child_meta_data_key is not None:
        out["meta_data_key"] = str(child_meta_data_key.text or "")
    child_meta_data_value = el.find("metaDataValue")
    if child_meta_data_value is not None:
        out["meta_data_value"] = str(child_meta_data_value.text or "")
    return out
