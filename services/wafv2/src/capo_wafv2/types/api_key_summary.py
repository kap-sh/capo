"""Generated from Smithy shape ``com.amazonaws.wafv2#APIKeySummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wafv2.types.api_key
    import capo_wafv2.types.api_key_version
    import capo_wafv2.types.timestamp
    import capo_wafv2.types.token_domains


class APIKeySummary(TypedDict, closed=True):
    token_domains: NotRequired["capo_wafv2.types.token_domains.TokenDomains"]
    """<p>The token domains that are defined in this API key. </p>"""
    api_key: NotRequired["capo_wafv2.types.api_key.APIKey"]
    """<p>The generated, encrypted API key. You can copy this for use in your JavaScript CAPTCHA integration. </p>"""
    creation_timestamp: NotRequired["capo_wafv2.types.timestamp.Timestamp"]
    """<p>The date and time that the key was created. </p>"""
    version: "capo_wafv2.types.api_key_version.APIKeyVersion"
    """<p>Internal value used by WAF to manage the key. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> APIKeySummary:
    out: APIKeySummary = {}  # type: ignore[typeddict-item]
    if data.get("TokenDomains") is not None:
        import capo_wafv2.types.token_domains

        out["token_domains"] = capo_wafv2.types.token_domains._deserialize_aws_json_1_1(
            data["TokenDomains"]
        )
    if data.get("APIKey") is not None:
        out["api_key"] = data["APIKey"]
    if data.get("CreationTimestamp") is not None:
        import capo_wafv2.types.timestamp

        out["creation_timestamp"] = (
            capo_wafv2.types.timestamp._deserialize_aws_json_1_1(
                data["CreationTimestamp"]
            )
        )
    if data.get("Version") is not None:
        out["version"] = data["Version"]
    else:
        out["version"] = 0
    return out
