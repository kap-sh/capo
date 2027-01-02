"""Generated from Smithy shape ``com.amazonaws.medialive#InputSource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string


class InputSource(TypedDict, closed=True):
    password_param: NotRequired["capo_medialive.types.__string.__string"]
    """The key used to extract the password from EC2 Parameter store."""
    url: NotRequired["capo_medialive.types.__string.__string"]
    """This represents the customer's source URL where stream is pulled from."""
    username: NotRequired["capo_medialive.types.__string.__string"]
    """The username for the input source."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InputSource:
    out: InputSource = {}  # type: ignore[typeddict-item]
    if data.get("passwordParam") is not None:
        out["password_param"] = data["passwordParam"]
    if data.get("url") is not None:
        out["url"] = data["url"]
    if data.get("username") is not None:
        out["username"] = data["username"]
    return out
