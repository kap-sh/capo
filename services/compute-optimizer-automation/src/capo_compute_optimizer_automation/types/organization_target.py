"""Generated from Smithy shape ``com.amazonaws.computeoptimizerautomation#OrganizationTarget``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_compute_optimizer_automation.errors import (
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
def _serialize_aws_json_1_0(value: OrganizationTarget) -> dict:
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


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: OrganizationTarget) -> dict:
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
