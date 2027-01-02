"""Generated from Smithy shape ``com.amazonaws.iam#WorkloadIdentityOutboundSignerConfiguration``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_iam._protocol.xml import Element
from capo_iam.errors import DeserializationError, SerializationError
from capo_iam.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_iam.types.workload_identity_private_ca


class WorkloadIdentityOutboundSignerConfigurationX509Member(TypedDict, closed=True):
    X509: "capo_iam.types.workload_identity_private_ca.WorkloadIdentityPrivateCa"


WorkloadIdentityOutboundSignerConfiguration: TypeAlias = (
    WorkloadIdentityOutboundSignerConfigurationX509Member | UnknownUnionMember
)


# --- awsQuery ser/de ---
def _serialize_query(
    value: WorkloadIdentityOutboundSignerConfiguration,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    if "$unknown" in value:
        raise SerializationError(
            f"WorkloadIdentityOutboundSignerConfiguration: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "X509" in value:
        import capo_iam.types.workload_identity_private_ca

        capo_iam.types.workload_identity_private_ca._serialize_query(
            value["X509"], pairs, f"{prefix}.X509"
        )
    else:
        raise SerializationError(
            "WorkloadIdentityOutboundSignerConfiguration: no variant present"
        )


def _deserialize_query(el: Element) -> WorkloadIdentityOutboundSignerConfiguration:
    for child in el:
        if child.tag == "X509":
            import capo_iam.types.workload_identity_private_ca

            return {
                "X509": capo_iam.types.workload_identity_private_ca._deserialize_query(
                    child
                )
            }
        else:
            return {"$unknown": {"name": child.tag}}
    raise DeserializationError(
        "WorkloadIdentityOutboundSignerConfiguration: no recognized variant element"
    )
