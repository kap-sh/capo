"""Generated from Smithy shape ``com.amazonaws.account#DeleteMpaConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_account.types.mpa_session_arn


class DeleteMpaConfigurationResponse(TypedDict, closed=True):
    mpa_session_arn: NotRequired["capo_account.types.mpa_session_arn.MpaSessionArn"]
    """<p>The Amazon Resource Name (ARN) of the approval session for the currently associated team.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteMpaConfigurationResponse) -> dict:
    out: dict = {}
    if "mpa_session_arn" in value:
        out["MpaSessionArn"] = value["mpa_session_arn"]
    return out


def deserialize_json(data: dict) -> DeleteMpaConfigurationResponse:
    out: DeleteMpaConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("MpaSessionArn") is not None:
        out["mpa_session_arn"] = data["MpaSessionArn"]
    return out
