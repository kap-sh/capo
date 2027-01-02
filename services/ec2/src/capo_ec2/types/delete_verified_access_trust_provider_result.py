"""Generated from Smithy shape ``com.amazonaws.ec2#DeleteVerifiedAccessTrustProviderResult``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.verified_access_trust_provider


class DeleteVerifiedAccessTrustProviderResult(TypedDict, closed=True):
    verified_access_trust_provider: NotRequired[
        "capo_ec2.types.verified_access_trust_provider.VerifiedAccessTrustProvider"
    ]
    """<p>Details about the Verified Access trust provider.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DeleteVerifiedAccessTrustProviderResult:
    out: DeleteVerifiedAccessTrustProviderResult = {}  # type: ignore[typeddict-item]
    child_verified_access_trust_provider = el.find("verifiedAccessTrustProvider")
    if child_verified_access_trust_provider is not None:
        import capo_ec2.types.verified_access_trust_provider

        out["verified_access_trust_provider"] = (
            capo_ec2.types.verified_access_trust_provider._deserialize_ec2_query(
                child_verified_access_trust_provider
            )
        )
    return out


def _redact_sensitive(value: DeleteVerifiedAccessTrustProviderResult) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "verified_access_trust_provider" in value:
        import capo_ec2.types.verified_access_trust_provider

        out["verified_access_trust_provider"] = (
            capo_ec2.types.verified_access_trust_provider._redact_sensitive(
                value["verified_access_trust_provider"]
            )
        )
    return out
