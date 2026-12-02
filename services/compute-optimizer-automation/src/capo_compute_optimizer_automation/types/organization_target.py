"""Generated from Smithy shape ``com.amazonaws.computeoptimizerautomation#OrganizationTarget``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_compute_optimizer_automation.errors import (
    DeserializationError,
    SerializationError,
)
from capo_compute_optimizer_automation.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_compute_optimizer_automation.types.account_id
    import capo_compute_optimizer_automation.types.organizational_unit_id


class OrganizationTargetAccountIdMember(TypedDict, closed=True):
    accountId: "capo_compute_optimizer_automation.types.account_id.AccountId"


class OrganizationTargetOrganizationalUnitIdMember(TypedDict, closed=True):
    organizationalUnitId: "capo_compute_optimizer_automation.types.organizational_unit_id.OrganizationalUnitId"


OrganizationTarget: TypeAlias = (
    OrganizationTargetAccountIdMember
    | OrganizationTargetOrganizationalUnitIdMember
    | UnknownUnionMember
)


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: OrganizationTarget) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"OrganizationTarget: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "accountId" in value:
        return {"accountId": value["accountId"]}
    elif "organizationalUnitId" in value:
        return {"organizationalUnitId": value["organizationalUnitId"]}
    else:
        raise SerializationError("OrganizationTarget: no variant present")


def deserialize_aws_json_1_0(data: dict) -> OrganizationTarget:
    if data.get("accountId") is not None:
        return {"accountId": data["accountId"]}
    elif data.get("organizationalUnitId") is not None:
        return {"organizationalUnitId": data["organizationalUnitId"]}
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("OrganizationTarget: no recognized variant key")


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: OrganizationTarget) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"OrganizationTarget: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "accountId" in value:
        return {"accountId": value["accountId"]}
    elif "organizationalUnitId" in value:
        return {"organizationalUnitId": value["organizationalUnitId"]}
    else:
        raise SerializationError("OrganizationTarget: no variant present")


def deserialize_cbor(data: dict) -> OrganizationTarget:
    if data.get("accountId") is not None:
        return {"accountId": data["accountId"]}
    elif data.get("organizationalUnitId") is not None:
        return {"organizationalUnitId": data["organizationalUnitId"]}
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("OrganizationTarget: no recognized variant key")
