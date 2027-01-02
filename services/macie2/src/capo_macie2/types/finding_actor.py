"""Generated from Smithy shape ``com.amazonaws.macie2#FindingActor``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.domain_details
    import capo_macie2.types.ip_address_details
    import capo_macie2.types.user_identity


class FindingActor(TypedDict, closed=True):
    domain_details: NotRequired["capo_macie2.types.domain_details.DomainDetails"]
    """<p>The domain name of the device that the entity used to perform the action on the affected resource.</p>"""
    ip_address_details: NotRequired[
        "capo_macie2.types.ip_address_details.IpAddressDetails"
    ]
    """<p>The IP address and related details about the device that the entity used to perform the action on the affected resource. The details can include information such as the owner and geographic location of the IP address.</p>"""
    user_identity: NotRequired["capo_macie2.types.user_identity.UserIdentity"]
    """<p>The type and other characteristics of the entity that performed the action on the affected resource. This value is null if the action was performed by an anonymous (unauthenticated) entity.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FindingActor:
    out: FindingActor = {}  # type: ignore[typeddict-item]
    if data.get("domainDetails") is not None:
        import capo_macie2.types.domain_details

        out["domain_details"] = capo_macie2.types.domain_details._deserialize_json(
            data["domainDetails"]
        )
    if data.get("ipAddressDetails") is not None:
        import capo_macie2.types.ip_address_details

        out["ip_address_details"] = (
            capo_macie2.types.ip_address_details._deserialize_json(
                data["ipAddressDetails"]
            )
        )
    if data.get("userIdentity") is not None:
        import capo_macie2.types.user_identity

        out["user_identity"] = capo_macie2.types.user_identity._deserialize_json(
            data["userIdentity"]
        )
    return out
