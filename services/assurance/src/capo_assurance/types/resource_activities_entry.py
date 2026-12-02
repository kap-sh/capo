"""Generated from Smithy shape ``com.amazonaws.assurance#ResourceActivitiesEntry``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_assurance.errors import DeserializationError, SerializationError
from capo_assurance.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_assurance.types.action_call_detail
    import capo_assurance.types.resource_call_detail
    import capo_assurance.types.session_detail


class ResourceActivitiesEntryActionDetailMember(TypedDict, closed=True):
    actionDetail: "capo_assurance.types.action_call_detail.ActionCallDetail"


class ResourceActivitiesEntryResourceDetailMember(TypedDict, closed=True):
    resourceDetail: "capo_assurance.types.resource_call_detail.ResourceCallDetail"


class ResourceActivitiesEntrySessionDetailMember(TypedDict, closed=True):
    sessionDetail: "capo_assurance.types.session_detail.SessionDetail"


ResourceActivitiesEntry: TypeAlias = (
    ResourceActivitiesEntryActionDetailMember
    | ResourceActivitiesEntryResourceDetailMember
    | ResourceActivitiesEntrySessionDetailMember
    | UnknownUnionMember
)


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ResourceActivitiesEntry) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ResourceActivitiesEntry: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "actionDetail" in value:
        import capo_assurance.types.action_call_detail

        return {
            "actionDetail": capo_assurance.types.action_call_detail.serialize_cbor(
                value["actionDetail"]
            )
        }
    elif "resourceDetail" in value:
        import capo_assurance.types.resource_call_detail

        return {
            "resourceDetail": capo_assurance.types.resource_call_detail.serialize_cbor(
                value["resourceDetail"]
            )
        }
    elif "sessionDetail" in value:
        import capo_assurance.types.session_detail

        return {
            "sessionDetail": capo_assurance.types.session_detail.serialize_cbor(
                value["sessionDetail"]
            )
        }
    else:
        raise SerializationError("ResourceActivitiesEntry: no variant present")


def deserialize_cbor(data: dict) -> ResourceActivitiesEntry:
    if data.get("actionDetail") is not None:
        import capo_assurance.types.action_call_detail

        return {
            "actionDetail": capo_assurance.types.action_call_detail.deserialize_cbor(
                data["actionDetail"]
            )
        }
    elif data.get("resourceDetail") is not None:
        import capo_assurance.types.resource_call_detail

        return {
            "resourceDetail": capo_assurance.types.resource_call_detail.deserialize_cbor(
                data["resourceDetail"]
            )
        }
    elif data.get("sessionDetail") is not None:
        import capo_assurance.types.session_detail

        return {
            "sessionDetail": capo_assurance.types.session_detail.deserialize_cbor(
                data["sessionDetail"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("ResourceActivitiesEntry: no recognized variant key")
