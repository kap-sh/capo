"""Generated from Smithy shape ``com.amazonaws.apiportal#EndpointConfigurationRequest``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_apiportal.errors import DeserializationError, SerializationError
from capo_apiportal.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_apiportal.types.acm_managed
    import capo_apiportal.types.none


class EndpointConfigurationRequestNoneMember(TypedDict, closed=True):
    none: "capo_apiportal.types.none.None_"


class EndpointConfigurationRequestAcmManagedMember(TypedDict, closed=True):
    acmManaged: "capo_apiportal.types.acm_managed.ACMManaged"


EndpointConfigurationRequest: TypeAlias = (
    EndpointConfigurationRequestNoneMember
    | EndpointConfigurationRequestAcmManagedMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def serialize_json(value: EndpointConfigurationRequest) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"EndpointConfigurationRequest: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "none" in value:
        import capo_apiportal.types.none

        return {"none": capo_apiportal.types.none.serialize_json(value["none"])}
    elif "acmManaged" in value:
        import capo_apiportal.types.acm_managed

        return {
            "acmManaged": capo_apiportal.types.acm_managed.serialize_json(
                value["acmManaged"]
            )
        }
    else:
        raise SerializationError("EndpointConfigurationRequest: no variant present")


def deserialize_json(data: dict) -> EndpointConfigurationRequest:
    if data.get("none") is not None:
        import capo_apiportal.types.none

        return {"none": capo_apiportal.types.none.deserialize_json(data["none"])}
    elif data.get("acmManaged") is not None:
        import capo_apiportal.types.acm_managed

        return {
            "acmManaged": capo_apiportal.types.acm_managed.deserialize_json(
                data["acmManaged"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "EndpointConfigurationRequest: no recognized variant key"
        )
