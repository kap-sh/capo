"""Generated from Smithy shape ``com.amazonaws.ec2#TransitGatewayRequestPolicyRuleMetaData``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.string


class TransitGatewayRequestPolicyRuleMetaData(TypedDict, closed=True):
    meta_data_key: NotRequired["capo_ec2.types.string.String"]
    """<p>The key of the metadata pair for the policy rule.</p>"""
    meta_data_value: NotRequired["capo_ec2.types.string.String"]
    """<p>The value of the metadata pair for the policy rule.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: TransitGatewayRequestPolicyRuleMetaData,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "meta_data_key" in value:
        pairs.append((f"{key_prefix}MetaDataKey", str(value["meta_data_key"])))
    if "meta_data_value" in value:
        pairs.append((f"{key_prefix}MetaDataValue", str(value["meta_data_value"])))
