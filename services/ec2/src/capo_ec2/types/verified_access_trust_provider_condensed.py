"""Generated from Smithy shape ``com.amazonaws.ec2#VerifiedAccessTrustProviderCondensed``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.device_trust_provider_type
    import capo_ec2.types.string
    import capo_ec2.types.trust_provider_type
    import capo_ec2.types.user_trust_provider_type


class VerifiedAccessTrustProviderCondensed(TypedDict, closed=True):
    verified_access_trust_provider_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the trust provider.</p>"""
    description: NotRequired["capo_ec2.types.string.String"]
    """<p>The description of trust provider.</p>"""
    trust_provider_type: NotRequired[
        "capo_ec2.types.trust_provider_type.TrustProviderType"
    ]
    """<p>The type of trust provider (user- or device-based).</p>"""
    user_trust_provider_type: NotRequired[
        "capo_ec2.types.user_trust_provider_type.UserTrustProviderType"
    ]
    """<p>The type of user-based trust provider.</p>"""
    device_trust_provider_type: NotRequired[
        "capo_ec2.types.device_trust_provider_type.DeviceTrustProviderType"
    ]
    """<p>The type of device-based trust provider.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> VerifiedAccessTrustProviderCondensed:
    out: VerifiedAccessTrustProviderCondensed = {}  # type: ignore[typeddict-item]
    child_verified_access_trust_provider_id = el.find("verifiedAccessTrustProviderId")
    if child_verified_access_trust_provider_id is not None:
        out["verified_access_trust_provider_id"] = str(
            child_verified_access_trust_provider_id.text or ""
        )
    child_description = el.find("description")
    if child_description is not None:
        out["description"] = str(child_description.text or "")
    child_trust_provider_type = el.find("trustProviderType")
    if child_trust_provider_type is not None:
        import capo_ec2.types.trust_provider_type

        out["trust_provider_type"] = (
            capo_ec2.types.trust_provider_type._deserialize_ec2_query(
                child_trust_provider_type
            )
        )
    child_user_trust_provider_type = el.find("userTrustProviderType")
    if child_user_trust_provider_type is not None:
        import capo_ec2.types.user_trust_provider_type

        out["user_trust_provider_type"] = (
            capo_ec2.types.user_trust_provider_type._deserialize_ec2_query(
                child_user_trust_provider_type
            )
        )
    child_device_trust_provider_type = el.find("deviceTrustProviderType")
    if child_device_trust_provider_type is not None:
        import capo_ec2.types.device_trust_provider_type

        out["device_trust_provider_type"] = (
            capo_ec2.types.device_trust_provider_type._deserialize_ec2_query(
                child_device_trust_provider_type
            )
        )
    return out
