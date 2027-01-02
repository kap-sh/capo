"""Generated from Smithy shape ``com.amazonaws.coda#DelegationTarget``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_coda.errors import DeserializationError, SerializationError
from capo_coda.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_coda.types.account_id
    import capo_coda.types.organization_target
    import capo_coda.types.organizational_units_target


class DelegationTargetAccountMember(TypedDict, closed=True):
    Account: "capo_coda.types.account_id.AccountId"


class DelegationTargetOrganizationMember(TypedDict, closed=True):
    Organization: "capo_coda.types.organization_target.OrganizationTarget"


class DelegationTargetOrganizationalUnitsMember(TypedDict, closed=True):
    OrganizationalUnits: (
        "capo_coda.types.organizational_units_target.OrganizationalUnitsTarget"
    )


DelegationTarget: TypeAlias = (
    DelegationTargetAccountMember
    | DelegationTargetOrganizationMember
    | DelegationTargetOrganizationalUnitsMember
    | UnknownUnionMember
)


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DelegationTarget) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"DelegationTarget: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "Account" in value:
        return {"Account": value["Account"]}
    elif "Organization" in value:
        import capo_coda.types.organization_target

        return {
            "Organization": capo_coda.types.organization_target._serialize_aws_json_1_0(
                value["Organization"]
            )
        }
    elif "OrganizationalUnits" in value:
        import capo_coda.types.organizational_units_target

        return {
            "OrganizationalUnits": capo_coda.types.organizational_units_target._serialize_aws_json_1_0(
                value["OrganizationalUnits"]
            )
        }
    else:
        raise SerializationError("DelegationTarget: no variant present")


def _deserialize_aws_json_1_0(data: dict) -> DelegationTarget:
    if data.get("Account") is not None:
        return {"Account": data["Account"]}
    elif data.get("Organization") is not None:
        import capo_coda.types.organization_target

        return {
            "Organization": capo_coda.types.organization_target._deserialize_aws_json_1_0(
                data["Organization"]
            )
        }
    elif data.get("OrganizationalUnits") is not None:
        import capo_coda.types.organizational_units_target

        return {
            "OrganizationalUnits": capo_coda.types.organizational_units_target._deserialize_aws_json_1_0(
                data["OrganizationalUnits"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("DelegationTarget: no recognized variant key")
