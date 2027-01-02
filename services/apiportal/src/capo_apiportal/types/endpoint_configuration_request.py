"""Generated from Smithy shape ``com.amazonaws.apiportal#EndpointConfigurationRequest``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_apiportal.errors import SerializationError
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
def _serialize_json(value: EndpointConfigurationRequest) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"EndpointConfigurationRequest: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "none" in value:
        import capo_apiportal.types.none

        return {"none": capo_apiportal.types.none._serialize_json(value["none"])}
    elif "acmManaged" in value:
        import capo_apiportal.types.acm_managed

        return {
            "acmManaged": capo_apiportal.types.acm_managed._serialize_json(
                value["acmManaged"]
            )
        }
    else:
        raise SerializationError("EndpointConfigurationRequest: no variant present")
