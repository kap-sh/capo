"""Generated from Smithy shape ``com.amazonaws.iam#WorkloadIdentityOutboundSignerDetailConfiguration``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_iam._protocol.xml import Element
from capo_iam.errors import DeserializationError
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
def _deserialize_query(
    el: Element,
) -> WorkloadIdentityOutboundSignerDetailConfiguration:
    for child in el:
        if child.tag == "X509":
            import capo_iam.types.workload_identity_private_ca

            return {
                "X509": capo_iam.types.workload_identity_private_ca._deserialize_query(
                    child
                )
            }
        elif child.tag == "Jwt":
            import capo_iam.types.workload_identity_jwt_signer_configuration

            return {
                "Jwt": capo_iam.types.workload_identity_jwt_signer_configuration._deserialize_query(
                    child
                )
            }
        else:
            return {"$unknown": {"name": child.tag}}
    raise DeserializationError(
        "WorkloadIdentityOutboundSignerDetailConfiguration: no recognized variant element"
    )
