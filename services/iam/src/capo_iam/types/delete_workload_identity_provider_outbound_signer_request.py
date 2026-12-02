"""Generated from Smithy shape ``com.amazonaws.iam#DeleteWorkloadIdentityProviderOutboundSignerRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.arn_type
    import capo_iam.types.workload_identity_outbound_signer_configuration


class DeleteWorkloadIdentityProviderOutboundSignerRequest(TypedDict, closed=True):
    workload_identity_provider_arn: "capo_iam.types.arn_type.arnType"
    """<p>The Amazon Resource Name (ARN) of the workload identity provider.</p>"""
    outbound_signer: "capo_iam.types.workload_identity_outbound_signer_configuration.WorkloadIdentityOutboundSignerConfiguration"
    """<p>The certificate authority of the signer to delete. Specify the <code>X509</code> member. <code>AccountId</code> must match the account recorded for the signer.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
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

    capo_iam.types.workload_identity_outbound_signer_configuration.serialize_query(
        value["outbound_signer"], pairs, f"{key_prefix}OutboundSigner"
    )


def deserialize_query(
    el: Element,
) -> DeleteWorkloadIdentityProviderOutboundSignerRequest:
    out: DeleteWorkloadIdentityProviderOutboundSignerRequest = {}  # type: ignore[typeddict-item]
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
    return out
