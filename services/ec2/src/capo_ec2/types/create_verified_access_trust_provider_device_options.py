"""Generated from Smithy shape ``com.amazonaws.ec2#CreateVerifiedAccessTrustProviderDeviceOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.string


class CreateVerifiedAccessTrustProviderDeviceOptions(TypedDict, closed=True):
    tenant_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the tenant application with the device-identity provider.</p>"""
    public_signing_key_url: NotRequired["capo_ec2.types.string.String"]
    """<p> The URL Amazon Web Services Verified Access will use to verify the authenticity of the device tokens. </p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: CreateVerifiedAccessTrustProviderDeviceOptions,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "tenant_id" in value:
        pairs.append((f"{key_prefix}TenantId", str(value["tenant_id"])))
    if "public_signing_key_url" in value:
        pairs.append(
            (f"{key_prefix}PublicSigningKeyUrl", str(value["public_signing_key_url"]))
        )
