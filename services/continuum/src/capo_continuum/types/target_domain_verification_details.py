"""Generated from Smithy shape ``com.amazonaws.continuum#TargetDomainVerificationDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_continuum.types.domain_verification_method
    import capo_continuum.types.target_domain_dns_verification
    import capo_continuum.types.target_domain_http_verification


class TargetDomainVerificationDetails(TypedDict, closed=True):
    method: NotRequired[
        "capo_continuum.types.domain_verification_method.DomainVerificationMethod"
    ]
    """<p>Type of domain ownership verification method.</p>"""
    dns_txt: NotRequired[
        "capo_continuum.types.target_domain_dns_verification.TargetDomainDnsVerification"
    ]
    """<p>Represents dns txt verification details.</p>"""
    http_route: NotRequired[
        "capo_continuum.types.target_domain_http_verification.TargetDomainHttpVerification"
    ]
    """<p>Represents http route verification details.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: TargetDomainVerificationDetails) -> dict:
    out: dict = {}
    if "method" in value:
        import capo_continuum.types.domain_verification_method

        out["method"] = capo_continuum.types.domain_verification_method.serialize_json(
            value["method"]
        )
    if "dns_txt" in value:
        import capo_continuum.types.target_domain_dns_verification

        out["dnsTxt"] = (
            capo_continuum.types.target_domain_dns_verification.serialize_json(
                value["dns_txt"]
            )
        )
    if "http_route" in value:
        import capo_continuum.types.target_domain_http_verification

        out["httpRoute"] = (
            capo_continuum.types.target_domain_http_verification.serialize_json(
                value["http_route"]
            )
        )
    return out


def deserialize_json(data: dict) -> TargetDomainVerificationDetails:
    out: TargetDomainVerificationDetails = {}  # type: ignore[typeddict-item]
    if data.get("method") is not None:
        import capo_continuum.types.domain_verification_method

        out["method"] = (
            capo_continuum.types.domain_verification_method.deserialize_json(
                data["method"]
            )
        )
    if data.get("dnsTxt") is not None:
        import capo_continuum.types.target_domain_dns_verification

        out["dns_txt"] = (
            capo_continuum.types.target_domain_dns_verification.deserialize_json(
                data["dnsTxt"]
            )
        )
    if data.get("httpRoute") is not None:
        import capo_continuum.types.target_domain_http_verification

        out["http_route"] = (
            capo_continuum.types.target_domain_http_verification.deserialize_json(
                data["httpRoute"]
            )
        )
    return out
