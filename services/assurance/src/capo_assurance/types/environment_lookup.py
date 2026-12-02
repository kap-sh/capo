"""Generated from Smithy shape ``com.amazonaws.assurance#EnvironmentLookup``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_assurance.errors import DeserializationError, SerializationError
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
def serialize_cbor(value: EnvironmentLookup) -> dict:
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


def deserialize_cbor(data: dict) -> EnvironmentLookup:
    if data.get("environmentArn") is not None:
        return {"environmentArn": data["environmentArn"]}
    elif data.get("domain") is not None:
        return {"domain": data["domain"]}
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("EnvironmentLookup: no recognized variant key")
