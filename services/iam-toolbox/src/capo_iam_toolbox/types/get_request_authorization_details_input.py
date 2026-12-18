"""Generated from Smithy shape ``com.amazonaws.iamtoolbox#GetRequestAuthorizationDetailsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iam_toolbox.types.authorization_id


class GetRequestAuthorizationDetailsInput(TypedDict, closed=True):
    authorization_id: "capo_iam_toolbox.types.authorization_id.AuthorizationId"
    """<p>The authorization ID received in the access denied error message. This ID identifies the specific request to retrieve details for.</p>"""
    next_token: NotRequired["str"]
    """<p>The pagination token from a previous call, used to retrieve the next page of evaluations. Omit this value on the first call.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetRequestAuthorizationDetailsInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetRequestAuthorizationDetailsInput:
    out: GetRequestAuthorizationDetailsInput = {}  # type: ignore[typeddict-item]
    if data.get("authorizationId") is not None:
        out["authorization_id"] = data["authorizationId"]
    else:
        out["authorization_id"] = ""
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
