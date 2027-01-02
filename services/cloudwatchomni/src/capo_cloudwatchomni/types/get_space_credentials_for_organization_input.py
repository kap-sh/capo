"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#GetSpaceCredentialsForOrganizationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.organization_credential_type
    import capo_cloudwatchomni.types.space_credential_request_context


class GetSpaceCredentialsForOrganizationInput(TypedDict, closed=True):
    context: "capo_cloudwatchomni.types.space_credential_request_context.SpaceCredentialRequestContext"
    """Context for credential resolution."""
    credential_type: "capo_cloudwatchomni.types.organization_credential_type.OrganizationCredentialType"
    """Selects which member-account credential to return."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GetSpaceCredentialsForOrganizationInput) -> dict:
    out: dict = {}
    import capo_cloudwatchomni.types.space_credential_request_context

    out["context"] = (
        capo_cloudwatchomni.types.space_credential_request_context._serialize_cbor(
            value["context"]
        )
    )
    import capo_cloudwatchomni.types.organization_credential_type

    out["credentialType"] = (
        capo_cloudwatchomni.types.organization_credential_type._serialize_cbor(
            value["credential_type"]
        )
    )
    return out
