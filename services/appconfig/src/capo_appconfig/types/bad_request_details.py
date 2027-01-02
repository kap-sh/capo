"""Generated from Smithy shape ``com.amazonaws.appconfig#BadRequestDetails``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_appconfig.errors import DeserializationError
from capo_appconfig.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_appconfig.types.invalid_configuration_detail_list


class BadRequestDetailsInvalidConfigurationMember(TypedDict, closed=True):
    InvalidConfiguration: "capo_appconfig.types.invalid_configuration_detail_list.InvalidConfigurationDetailList"


BadRequestDetails: TypeAlias = (
    BadRequestDetailsInvalidConfigurationMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BadRequestDetails:
    if data.get("InvalidConfiguration") is not None:
        import capo_appconfig.types.invalid_configuration_detail_list

        return {
            "InvalidConfiguration": capo_appconfig.types.invalid_configuration_detail_list._deserialize_json(
                data["InvalidConfiguration"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("BadRequestDetails: no recognized variant key")
