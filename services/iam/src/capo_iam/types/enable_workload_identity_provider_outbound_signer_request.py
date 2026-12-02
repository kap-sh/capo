"""Generated from Smithy shape ``com.amazonaws.iam#EnableWorkloadIdentityProviderOutboundSignerRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.arn_type
    import capo_iam.types.workload_identity_outbound_signer_type_type
    import capo_iam.types.workload_identity_signing_delay_in_hours_type


class EnableWorkloadIdentityProviderOutboundSignerRequest(TypedDict, closed=True):
    workload_identity_provider_arn: "capo_iam.types.arn_type.arnType"
    """<p>The Amazon Resource Name (ARN) of the workload identity provider.</p>"""
    signer_type: "capo_iam.types.workload_identity_outbound_signer_type_type.workloadIdentityOutboundSignerTypeType"
    """<p>The credential format to resume. The value must be <code>X509</code>. IAM rejects <code>JWT</code>, because IAM manages the outbound signers for JWT credentials, and you cannot disable, enable or delete them.</p>"""
    signing_delay_in_hours: NotRequired[
        "capo_iam.types.workload_identity_signing_delay_in_hours_type.workloadIdentitySigningDelayInHoursType"
    ]
    """<p>The number of hours before each resumed signer starts signing.</p> <p>Default: 1.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: EnableWorkloadIdentityProviderOutboundSignerRequest,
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
    import capo_iam.types.workload_identity_outbound_signer_type_type

    capo_iam.types.workload_identity_outbound_signer_type_type.serialize_query(
        value["signer_type"], pairs, f"{key_prefix}SignerType"
    )
    if "signing_delay_in_hours" in value:
        pairs.append(
            (f"{key_prefix}SigningDelayInHours", str(value["signing_delay_in_hours"]))
        )


def deserialize_query(
    el: Element,
) -> EnableWorkloadIdentityProviderOutboundSignerRequest:
    out: EnableWorkloadIdentityProviderOutboundSignerRequest = {}  # type: ignore[typeddict-item]
    child_workload_identity_provider_arn = el.find("WorkloadIdentityProviderArn")
    if child_workload_identity_provider_arn is not None:
        out["workload_identity_provider_arn"] = str(
            child_workload_identity_provider_arn.text or ""
        )
    else:
        out["workload_identity_provider_arn"] = ""
    child_signer_type = el.find("SignerType")
    if child_signer_type is not None:
        import capo_iam.types.workload_identity_outbound_signer_type_type

        out["signer_type"] = (
            capo_iam.types.workload_identity_outbound_signer_type_type.deserialize_query(
                child_signer_type
            )
        )
    else:
        import typing

        out["signer_type"] = typing.cast(
            "capo_iam.types.workload_identity_outbound_signer_type_type.workloadIdentityOutboundSignerTypeType",
            "",
        )
    child_signing_delay_in_hours = el.find("SigningDelayInHours")
    if child_signing_delay_in_hours is not None:
        out["signing_delay_in_hours"] = int(child_signing_delay_in_hours.text or "")
    return out
