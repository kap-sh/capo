"""Generated from Smithy shape ``com.amazonaws.iam#UpdateWorkloadIdentityProviderOutboundSignerRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iam.types.arn_type
    import capo_iam.types.workload_identity_outbound_signer_configuration
    import capo_iam.types.workload_identity_signing_delay_in_hours_type


class UpdateWorkloadIdentityProviderOutboundSignerRequest(TypedDict, closed=True):
    workload_identity_provider_arn: "capo_iam.types.arn_type.arnType"
    """<p>The Amazon Resource Name (ARN) of the workload identity provider.</p>"""
    outbound_signer: "capo_iam.types.workload_identity_outbound_signer_configuration.WorkloadIdentityOutboundSignerConfiguration"
    """<p>The certificate authority to rotate to. Specify the <code>X509</code> member.</p>"""
    signing_delay_in_hours: NotRequired[
        "capo_iam.types.workload_identity_signing_delay_in_hours_type.workloadIdentitySigningDelayInHoursType"
    ]
    """<p>The number of hours before the incoming authority starts signing.</p> <p>Default: 24.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: UpdateWorkloadIdentityProviderOutboundSignerRequest,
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
    if "signing_delay_in_hours" in value:
        pairs.append(
            (f"{key_prefix}SigningDelayInHours", str(value["signing_delay_in_hours"]))
        )
