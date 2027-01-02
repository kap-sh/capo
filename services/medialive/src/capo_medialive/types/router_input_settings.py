"""Generated from Smithy shape ``com.amazonaws.medialive#RouterInputSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__list_of_router_destination
    import capo_medialive.types.__string
    import capo_medialive.types.router_encryption_type


class RouterInputSettings(TypedDict, closed=True):
    destinations: NotRequired[
        "capo_medialive.types.__list_of_router_destination.__listOfRouterDestination"
    ]
    """MediaConnect Router destinations associated with the MediaLive Input."""
    encryption_type: NotRequired[
        "capo_medialive.types.router_encryption_type.RouterEncryptionType"
    ]
    secret_arn: NotRequired["capo_medialive.types.__string.__string"]
    """ARN of the secret used to encrypt this input."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RouterInputSettings:
    out: RouterInputSettings = {}  # type: ignore[typeddict-item]
    if data.get("destinations") is not None:
        import capo_medialive.types.__list_of_router_destination

        out["destinations"] = (
            capo_medialive.types.__list_of_router_destination._deserialize_json(
                data["destinations"]
            )
        )
    if data.get("encryptionType") is not None:
        import capo_medialive.types.router_encryption_type

        out["encryption_type"] = (
            capo_medialive.types.router_encryption_type._deserialize_json(
                data["encryptionType"]
            )
        )
    if data.get("secretArn") is not None:
        out["secret_arn"] = data["secretArn"]
    return out
