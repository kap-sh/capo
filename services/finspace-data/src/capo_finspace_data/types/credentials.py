"""Generated from Smithy shape ``com.amazonaws.finspacedata#Credentials``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_finspace_data.types.string_value_length1to2552
    import capo_finspace_data.types.string_value_max_length1000


class Credentials(TypedDict, closed=True):
    access_key_id: NotRequired[
        "capo_finspace_data.types.string_value_length1to2552.StringValueLength1to2552"
    ]
    """<p>The access key identifier.</p>"""
    secret_access_key: NotRequired[
        "capo_finspace_data.types.string_value_max_length1000.stringValueMaxLength1000"
    ]
    """<p>The access key.</p>"""
    session_token: NotRequired[
        "capo_finspace_data.types.string_value_max_length1000.stringValueMaxLength1000"
    ]
    """<p>The session token.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Credentials:
    out: Credentials = {}  # type: ignore[typeddict-item]
    if data.get("accessKeyId") is not None:
        out["access_key_id"] = data["accessKeyId"]
    if data.get("secretAccessKey") is not None:
        out["secret_access_key"] = data["secretAccessKey"]
    if data.get("sessionToken") is not None:
        out["session_token"] = data["sessionToken"]
    return out
