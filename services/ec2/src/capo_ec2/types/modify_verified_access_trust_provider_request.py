"""Generated from Smithy shape ``com.amazonaws.ec2#ModifyVerifiedAccessTrustProviderRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.modify_verified_access_native_application_oidc_options
    import capo_ec2.types.modify_verified_access_trust_provider_device_options
    import capo_ec2.types.modify_verified_access_trust_provider_oidc_options
    import capo_ec2.types.string
    import capo_ec2.types.verified_access_sse_specification_request
    import capo_ec2.types.verified_access_trust_provider_id


class ModifyVerifiedAccessTrustProviderRequest(TypedDict, closed=True):
    verified_access_trust_provider_id: NotRequired[
        "capo_ec2.types.verified_access_trust_provider_id.VerifiedAccessTrustProviderId"
    ]
    """<p>The ID of the Verified Access trust provider.</p>"""
    oidc_options: NotRequired[
        "capo_ec2.types.modify_verified_access_trust_provider_oidc_options.ModifyVerifiedAccessTrustProviderOidcOptions"
    ]
    """<p>The options for an OpenID Connect-compatible user-identity trust provider.</p>"""
    device_options: NotRequired[
        "capo_ec2.types.modify_verified_access_trust_provider_device_options.ModifyVerifiedAccessTrustProviderDeviceOptions"
    ]
    """<p>The options for a device-based trust provider. This parameter is required when the provider type is <code>device</code>.</p>"""
    description: NotRequired["capo_ec2.types.string.String"]
    """<p>A description for the Verified Access trust provider.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    client_token: NotRequired["capo_ec2.types.string.String"]
    """<p>A unique, case-sensitive token that you provide to ensure idempotency of your modification request. For more information, see <a href="https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html">Ensuring idempotency</a>.</p>"""
    sse_specification: NotRequired[
        "capo_ec2.types.verified_access_sse_specification_request.VerifiedAccessSseSpecificationRequest"
    ]
    """<p>The options for server side encryption.</p>"""
    native_application_oidc_options: NotRequired[
        "capo_ec2.types.modify_verified_access_native_application_oidc_options.ModifyVerifiedAccessNativeApplicationOidcOptions"
    ]
    """<p>The OpenID Connect (OIDC) options.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ModifyVerifiedAccessTrustProviderRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "verified_access_trust_provider_id" in value:
        pairs.append(
            (
                f"{key_prefix}VerifiedAccessTrustProviderId",
                str(value["verified_access_trust_provider_id"]),
            )
        )
    if "oidc_options" in value:
        import capo_ec2.types.modify_verified_access_trust_provider_oidc_options

        capo_ec2.types.modify_verified_access_trust_provider_oidc_options._serialize_ec2_query(
            value["oidc_options"], pairs, f"{key_prefix}OidcOptions"
        )
    if "device_options" in value:
        import capo_ec2.types.modify_verified_access_trust_provider_device_options

        capo_ec2.types.modify_verified_access_trust_provider_device_options._serialize_ec2_query(
            value["device_options"], pairs, f"{key_prefix}DeviceOptions"
        )
    if "description" in value:
        pairs.append((f"{key_prefix}Description", str(value["description"])))
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "client_token" in value:
        pairs.append((f"{key_prefix}ClientToken", str(value["client_token"])))
    if "sse_specification" in value:
        import capo_ec2.types.verified_access_sse_specification_request

        capo_ec2.types.verified_access_sse_specification_request._serialize_ec2_query(
            value["sse_specification"], pairs, f"{key_prefix}SseSpecification"
        )
    if "native_application_oidc_options" in value:
        import capo_ec2.types.modify_verified_access_native_application_oidc_options

        capo_ec2.types.modify_verified_access_native_application_oidc_options._serialize_ec2_query(
            value["native_application_oidc_options"],
            pairs,
            f"{key_prefix}NativeApplicationOidcOptions",
        )


def _redact_sensitive(
    value: ModifyVerifiedAccessTrustProviderRequest,
) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "oidc_options" in value:
        import capo_ec2.types.modify_verified_access_trust_provider_oidc_options

        out["oidc_options"] = (
            capo_ec2.types.modify_verified_access_trust_provider_oidc_options._redact_sensitive(
                value["oidc_options"]
            )
        )
    if "native_application_oidc_options" in value:
        import capo_ec2.types.modify_verified_access_native_application_oidc_options

        out["native_application_oidc_options"] = (
            capo_ec2.types.modify_verified_access_native_application_oidc_options._redact_sensitive(
                value["native_application_oidc_options"]
            )
        )
    return out
