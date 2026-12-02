"""Generated from Smithy shape ``com.amazonaws.iam#CreateWorkloadIdentityProviderOutboundSignerRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.arn_type
    import capo_iam.types.workload_identity_outbound_signer_configuration
    import capo_iam.types.workload_identity_signing_delay_in_hours_type


class CreateWorkloadIdentityProviderOutboundSignerRequest(TypedDict, closed=True):
    workload_identity_provider_arn: "capo_iam.types.arn_type.arnType"
    """<p>The Amazon Resource Name (ARN) of the workload identity provider.</p>"""
    outbound_signer: "capo_iam.types.workload_identity_outbound_signer_configuration.WorkloadIdentityOutboundSignerConfiguration"
    """<p>The certificate authority to attach. Specify the <code>X509</code> member.</p>"""
    signing_delay_in_hours: NotRequired[
        "capo_iam.types.workload_identity_signing_delay_in_hours_type.workloadIdentitySigningDelayInHoursType"
    ]
    """<p>The number of hours before the new signer starts signing. During that time IAM publishes the signer's trust material, so verifiers can obtain it before the signer starts signing.</p> <p>Default: 1.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: CreateWorkloadIdentityProviderOutboundSignerRequest,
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

    capo_iam.types.workload_identity_outbound_signer_configuration.serialize_query(
        value["outbound_signer"], pairs, f"{key_prefix}OutboundSigner"
    )
    if "signing_delay_in_hours" in value:
        pairs.append(
            (f"{key_prefix}SigningDelayInHours", str(value["signing_delay_in_hours"]))
        )


def deserialize_query(
    el: Element,
) -> CreateWorkloadIdentityProviderOutboundSignerRequest:
    out: CreateWorkloadIdentityProviderOutboundSignerRequest = {}  # type: ignore[typeddict-item]
    child_workload_identity_provider_arn = el.find("WorkloadIdentityProviderArn")
    if child_workload_identity_provider_arn is not None:
        out["workload_identity_provider_arn"] = str(
            child_workload_identity_provider_arn.text or ""
        )
    else:
        out["workload_identity_provider_arn"] = ""
    child_outbound_signer = el.find("OutboundSigner")
    if child_outbound_signer is not None:
        import capo_iam.types.workload_identity_outbound_signer_configuration

        out["outbound_signer"] = (
            capo_iam.types.workload_identity_outbound_signer_configuration.deserialize_query(
                child_outbound_signer
            )
        )
    else:
        out["outbound_signer"] = {"$unknown": {"name": ""}}
    child_signing_delay_in_hours = el.find("SigningDelayInHours")
    if child_signing_delay_in_hours is not None:
        out["signing_delay_in_hours"] = int(child_signing_delay_in_hours.text or "")
    return out
