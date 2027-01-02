"""Generated from Smithy shape ``com.amazonaws.wafv2#GetRateBasedStatementManagedKeysResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wafv2.types.rate_based_statement_managed_keys_ip_set


class GetRateBasedStatementManagedKeysResponse(TypedDict, closed=True):
    managed_keys_ipv4: NotRequired[
        "capo_wafv2.types.rate_based_statement_managed_keys_ip_set.RateBasedStatementManagedKeysIPSet"
    ]
    """<p>The keys that are of Internet Protocol version 4 (IPv4). </p>"""
    managed_keys_ipv6: NotRequired[
        "capo_wafv2.types.rate_based_statement_managed_keys_ip_set.RateBasedStatementManagedKeysIPSet"
    ]
    """<p>The keys that are of Internet Protocol version 6 (IPv6). </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetRateBasedStatementManagedKeysResponse:
    out: GetRateBasedStatementManagedKeysResponse = {}  # type: ignore[typeddict-item]
    if data.get("ManagedKeysIPV4") is not None:
        import capo_wafv2.types.rate_based_statement_managed_keys_ip_set

        out["managed_keys_ipv4"] = (
            capo_wafv2.types.rate_based_statement_managed_keys_ip_set._deserialize_aws_json_1_1(
                data["ManagedKeysIPV4"]
            )
        )
    if data.get("ManagedKeysIPV6") is not None:
        import capo_wafv2.types.rate_based_statement_managed_keys_ip_set

        out["managed_keys_ipv6"] = (
            capo_wafv2.types.rate_based_statement_managed_keys_ip_set._deserialize_aws_json_1_1(
                data["ManagedKeysIPV6"]
            )
        )
    return out
