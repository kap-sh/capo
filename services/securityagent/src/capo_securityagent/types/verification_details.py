"""Generated from Smithy shape ``com.amazonaws.securityagent#VerificationDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityagent.types.dns_verification
    import capo_securityagent.types.domain_verification_method
    import capo_securityagent.types.http_verification


class VerificationDetails(TypedDict, closed=True):
    method: NotRequired[
        "capo_securityagent.types.domain_verification_method.DomainVerificationMethod"
    ]
    """<p>The verification method used for the target domain.</p>"""
    dns_txt: NotRequired["capo_securityagent.types.dns_verification.DnsVerification"]
    """<p>The DNS TXT verification details.</p>"""
    http_route: NotRequired[
        "capo_securityagent.types.http_verification.HttpVerification"
    ]
    """<p>The HTTP route verification details.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> VerificationDetails:
    out: VerificationDetails = {}  # type: ignore[typeddict-item]
    if data.get("method") is not None:
        import capo_securityagent.types.domain_verification_method

        out["method"] = (
            capo_securityagent.types.domain_verification_method._deserialize_json(
                data["method"]
            )
        )
    if data.get("dnsTxt") is not None:
        import capo_securityagent.types.dns_verification

        out["dns_txt"] = capo_securityagent.types.dns_verification._deserialize_json(
            data["dnsTxt"]
        )
    if data.get("httpRoute") is not None:
        import capo_securityagent.types.http_verification

        out["http_route"] = (
            capo_securityagent.types.http_verification._deserialize_json(
                data["httpRoute"]
            )
        )
    return out
