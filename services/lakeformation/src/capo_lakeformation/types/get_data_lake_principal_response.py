"""Generated from Smithy shape ``com.amazonaws.lakeformation#GetDataLakePrincipalResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lakeformation.types.identity_string


class GetDataLakePrincipalResponse(TypedDict, closed=True):
    identity: NotRequired["capo_lakeformation.types.identity_string.IdentityString"]
    """<p>A unique identifier of the invoking principal.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetDataLakePrincipalResponse:
    out: GetDataLakePrincipalResponse = {}  # type: ignore[typeddict-item]
    if data.get("Identity") is not None:
        out["identity"] = data["Identity"]
    return out
