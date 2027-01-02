"""Generated from Smithy shape ``com.amazonaws.assurance#OrganizationalUnitIdsUpdate``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_assurance.errors import SerializationError
from capo_assurance.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_assurance.types.organizational_unit_id_list


class OrganizationalUnitIdsUpdateOrganizationalUnitIdsMember(TypedDict, closed=True):
    organizationalUnitIds: (
        "capo_assurance.types.organizational_unit_id_list.OrganizationalUnitIdList"
    )


class OrganizationalUnitIdsUpdateClearedMember(TypedDict, closed=True):
    cleared: "bool"


OrganizationalUnitIdsUpdate: TypeAlias = (
    OrganizationalUnitIdsUpdateOrganizationalUnitIdsMember
    | OrganizationalUnitIdsUpdateClearedMember
    | UnknownUnionMember
)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: OrganizationalUnitIdsUpdate) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"OrganizationalUnitIdsUpdate: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "organizationalUnitIds" in value:
        import capo_assurance.types.organizational_unit_id_list

        return {
            "organizationalUnitIds": capo_assurance.types.organizational_unit_id_list._serialize_cbor(
                value["organizationalUnitIds"]
            )
        }
    elif "cleared" in value:
        return {"cleared": value["cleared"]}
    else:
        raise SerializationError("OrganizationalUnitIdsUpdate: no variant present")
