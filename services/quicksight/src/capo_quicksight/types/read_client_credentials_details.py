"""Generated from Smithy shape ``com.amazonaws.quicksight#ReadClientCredentialsDetails``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_quicksight.errors import DeserializationError
from capo_quicksight.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_quicksight.types.read_client_credentials_grant_details


class ReadClientCredentialsDetailsReadClientCredentialsGrantDetailsMember(
    TypedDict, closed=True
):
    ReadClientCredentialsGrantDetails: "capo_quicksight.types.read_client_credentials_grant_details.ReadClientCredentialsGrantDetails"


ReadClientCredentialsDetails: TypeAlias = (
    ReadClientCredentialsDetailsReadClientCredentialsGrantDetailsMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ReadClientCredentialsDetails:
    if data.get("ReadClientCredentialsGrantDetails") is not None:
        import capo_quicksight.types.read_client_credentials_grant_details

        return {
            "ReadClientCredentialsGrantDetails": capo_quicksight.types.read_client_credentials_grant_details._deserialize_json(
                data["ReadClientCredentialsGrantDetails"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "ReadClientCredentialsDetails: no recognized variant key"
        )
