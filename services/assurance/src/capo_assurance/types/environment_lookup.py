"""Generated from Smithy shape ``com.amazonaws.assurance#EnvironmentLookup``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_assurance.errors import SerializationError
from capo_assurance.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_assurance.types.domain_identifier
    import capo_assurance.types.environment_arn


class EnvironmentLookupEnvironmentArnMember(TypedDict, closed=True):
    environmentArn: "capo_assurance.types.environment_arn.EnvironmentArn"


class EnvironmentLookupDomainMember(TypedDict, closed=True):
    domain: "capo_assurance.types.domain_identifier.DomainIdentifier"


EnvironmentLookup: TypeAlias = (
    EnvironmentLookupEnvironmentArnMember
    | EnvironmentLookupDomainMember
    | UnknownUnionMember
)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: EnvironmentLookup) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"EnvironmentLookup: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "environmentArn" in value:
        return {"environmentArn": value["environmentArn"]}
    elif "domain" in value:
        return {"domain": value["domain"]}
    else:
        raise SerializationError("EnvironmentLookup: no variant present")
