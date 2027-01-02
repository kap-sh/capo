"""Generated from Smithy shape ``com.amazonaws.iam#DeleteWorkloadIdentityProviderOutboundSignerRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iam.types.arn_type
    import capo_iam.types.workload_identity_outbound_signer_configuration


class DeleteWorkloadIdentityProviderOutboundSignerRequest(TypedDict, closed=True):
    workload_identity_provider_arn: "capo_iam.types.arn_type.arnType"
    """<p>The Amazon Resource Name (ARN) of the workload identity provider.</p>"""
    outbound_signer: "capo_iam.types.workload_identity_outbound_signer_configuration.WorkloadIdentityOutboundSignerConfiguration"
    """<p>The certificate authority of the signer to delete. Specify the <code>X509</code> member. <code>AccountId</code> must match the account recorded for the signer.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DeleteWorkloadIdentityProviderOutboundSignerRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append(
        (
            f"{key_prefix}WorkloadIdentityProviderArn",
            str(value["workload_identity_provider_arn"]),
        )
    )
    import capo_iam.types.workload_identity_outbound_signer_configuration

    capo_iam.types.workload_identity_outbound_signer_configuration._serialize_query(
        value["outbound_signer"], pairs, f"{key_prefix}OutboundSigner"
    )
