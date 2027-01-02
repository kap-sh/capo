"""Generated from Smithy shape ``com.amazonaws.quicksight#ClientCredentialsDetails``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_quicksight.errors import SerializationError
from capo_quicksight.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_quicksight.types.client_credentials_grant_details


class ClientCredentialsDetailsClientCredentialsGrantDetailsMember(
    TypedDict, closed=True
):
    ClientCredentialsGrantDetails: "capo_quicksight.types.client_credentials_grant_details.ClientCredentialsGrantDetails"


ClientCredentialsDetails: TypeAlias = (
    ClientCredentialsDetailsClientCredentialsGrantDetailsMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: ClientCredentialsDetails) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ClientCredentialsDetails: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "ClientCredentialsGrantDetails" in value:
        import capo_quicksight.types.client_credentials_grant_details

        return {
            "ClientCredentialsGrantDetails": capo_quicksight.types.client_credentials_grant_details._serialize_json(
                value["ClientCredentialsGrantDetails"]
            )
        }
    else:
        raise SerializationError("ClientCredentialsDetails: no variant present")


def _redact_sensitive(value: ClientCredentialsDetails) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "ClientCredentialsGrantDetails" in value:
        import capo_quicksight.types.client_credentials_grant_details

        out["ClientCredentialsGrantDetails"] = (
            capo_quicksight.types.client_credentials_grant_details._redact_sensitive(
                value["ClientCredentialsGrantDetails"]
            )
        )
    return out
