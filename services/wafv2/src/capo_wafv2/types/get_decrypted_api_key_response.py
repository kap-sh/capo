"""Generated from Smithy shape ``com.amazonaws.wafv2#GetDecryptedAPIKeyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wafv2.types.timestamp
    import capo_wafv2.types.token_domains


class GetDecryptedAPIKeyResponse(TypedDict, closed=True):
    token_domains: NotRequired["capo_wafv2.types.token_domains.TokenDomains"]
    """<p>The token domains that are defined in this API key. </p>"""
    creation_timestamp: NotRequired["capo_wafv2.types.timestamp.Timestamp"]
    """<p>The date and time that the key was created. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetDecryptedAPIKeyResponse:
    out: GetDecryptedAPIKeyResponse = {}  # type: ignore[typeddict-item]
    if data.get("TokenDomains") is not None:
        import capo_wafv2.types.token_domains

        out["token_domains"] = capo_wafv2.types.token_domains._deserialize_aws_json_1_1(
            data["TokenDomains"]
        )
    if data.get("CreationTimestamp") is not None:
        import capo_wafv2.types.timestamp

        out["creation_timestamp"] = (
            capo_wafv2.types.timestamp._deserialize_aws_json_1_1(
                data["CreationTimestamp"]
            )
        )
    return out
