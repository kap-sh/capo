"""Generated from Smithy shape ``com.amazonaws.medialive#InputSourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string


class InputSourceRequest(TypedDict, closed=True):
    password_param: NotRequired["capo_medialive.types.__string.__string"]
    """The key used to extract the password from EC2 Parameter store."""
    url: NotRequired["capo_medialive.types.__string.__string"]
    """This represents the customer's source URL where stream is pulled from."""
    username: NotRequired["capo_medialive.types.__string.__string"]
    """The username for the input source."""


# --- restJson1 ser/de ---
def _serialize_json(value: InputSourceRequest) -> dict:
    out: dict = {}
    if "password_param" in value:
        out["passwordParam"] = value["password_param"]
    if "url" in value:
        out["url"] = value["url"]
    if "username" in value:
        out["username"] = value["username"]
    return out
