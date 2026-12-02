"""Generated from Smithy shape ``com.amazonaws.iam#WorkloadIdentityOutboundSignerDetailConfiguration``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_iam._protocol.xml import Element
from capo_iam.errors import DeserializationError, SerializationError
from capo_iam.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_iam.types.workload_identity_jwt_signer_configuration
    import capo_iam.types.workload_identity_private_ca


class WorkloadIdentityOutboundSignerDetailConfigurationX509Member(
    TypedDict, closed=True
):
    X509: "capo_iam.types.workload_identity_private_ca.WorkloadIdentityPrivateCa"


class WorkloadIdentityOutboundSignerDetailConfigurationJwtMember(
    TypedDict, closed=True
):
    Jwt: "capo_iam.types.workload_identity_jwt_signer_configuration.WorkloadIdentityJwtSignerConfiguration"


WorkloadIdentityOutboundSignerDetailConfiguration: TypeAlias = (
    WorkloadIdentityOutboundSignerDetailConfigurationX509Member
    | WorkloadIdentityOutboundSignerDetailConfigurationJwtMember
    | UnknownUnionMember
)


# --- awsQuery ser/de ---
def serialize_query(
    value: WorkloadIdentityOutboundSignerDetailConfiguration,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    if "$unknown" in value:
        raise SerializationError(
            f"WorkloadIdentityOutboundSignerDetailConfiguration: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "X509" in value:
        import capo_iam.types.workload_identity_private_ca

        capo_iam.types.workload_identity_private_ca.serialize_query(
            value["X509"], pairs, f"{prefix}.X509"
        )
    elif "Jwt" in value:
        import capo_iam.types.workload_identity_jwt_signer_configuration

        capo_iam.types.workload_identity_jwt_signer_configuration.serialize_query(
            value["Jwt"], pairs, f"{prefix}.Jwt"
        )
    else:
        raise SerializationError(
            "WorkloadIdentityOutboundSignerDetailConfiguration: no variant present"
        )


def deserialize_query(el: Element) -> WorkloadIdentityOutboundSignerDetailConfiguration:
    for child in el:
        if child.tag == "X509":
            import capo_iam.types.workload_identity_private_ca

            return {
                "X509": capo_iam.types.workload_identity_private_ca.deserialize_query(
                    child
                )
            }
        elif child.tag == "Jwt":
            import capo_iam.types.workload_identity_jwt_signer_configuration

            return {
                "Jwt": capo_iam.types.workload_identity_jwt_signer_configuration.deserialize_query(
                    child
                )
            }
        else:
            return {"$unknown": {"name": child.tag}}
    raise DeserializationError(
        "WorkloadIdentityOutboundSignerDetailConfiguration: no recognized variant element"
    )
