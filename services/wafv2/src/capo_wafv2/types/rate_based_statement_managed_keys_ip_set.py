"""Generated from Smithy shape ``com.amazonaws.wafv2#RateBasedStatementManagedKeysIPSet``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wafv2.types.ip_address_version
    import capo_wafv2.types.ip_addresses


class RateBasedStatementManagedKeysIPSet(TypedDict, closed=True):
    ip_address_version: NotRequired[
        "capo_wafv2.types.ip_address_version.IPAddressVersion"
    ]
    """<p>The version of the IP addresses, either <code>IPV4</code> or <code>IPV6</code>. </p>"""
    addresses: NotRequired["capo_wafv2.types.ip_addresses.IPAddresses"]
    """<p>The IP addresses that are currently blocked.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RateBasedStatementManagedKeysIPSet:
    out: RateBasedStatementManagedKeysIPSet = {}  # type: ignore[typeddict-item]
    if data.get("IPAddressVersion") is not None:
        import capo_wafv2.types.ip_address_version

        out["ip_address_version"] = (
            capo_wafv2.types.ip_address_version._deserialize_aws_json_1_1(
                data["IPAddressVersion"]
            )
        )
    if data.get("Addresses") is not None:
        import capo_wafv2.types.ip_addresses

        out["addresses"] = capo_wafv2.types.ip_addresses._deserialize_aws_json_1_1(
            data["Addresses"]
        )
    return out
