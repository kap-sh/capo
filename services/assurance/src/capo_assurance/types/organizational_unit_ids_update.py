"""Generated from Smithy shape ``com.amazonaws.assurance#OrganizationalUnitIdsUpdate``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_assurance.errors import DeserializationError, SerializationError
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
def serialize_cbor(value: OrganizationalUnitIdsUpdate) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"OrganizationalUnitIdsUpdate: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "organizationalUnitIds" in value:
        import capo_assurance.types.organizational_unit_id_list

        return {
            "organizationalUnitIds": capo_assurance.types.organizational_unit_id_list.serialize_cbor(
                value["organizationalUnitIds"]
            )
        }
    elif "cleared" in value:
        return {"cleared": value["cleared"]}
    else:
        raise SerializationError("OrganizationalUnitIdsUpdate: no variant present")


def deserialize_cbor(data: dict) -> OrganizationalUnitIdsUpdate:
    if data.get("organizationalUnitIds") is not None:
        import capo_assurance.types.organizational_unit_id_list

        return {
            "organizationalUnitIds": capo_assurance.types.organizational_unit_id_list.deserialize_cbor(
                data["organizationalUnitIds"]
            )
        }
    elif data.get("cleared") is not None:
        return {"cleared": data["cleared"]}
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "OrganizationalUnitIdsUpdate: no recognized variant key"
        )
