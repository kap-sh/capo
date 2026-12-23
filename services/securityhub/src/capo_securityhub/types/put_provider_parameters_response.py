"""Generated from Smithy shape ``com.amazonaws.securityhub#PutProviderParametersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.message_id
    import capo_securityhub.types.non_empty_string


class PutProviderParametersResponse(TypedDict, closed=True):
    message_id: NotRequired["capo_securityhub.types.message_id.MessageId"]
    """<p>The identifier of the provisioning request.</p>"""
    error: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>A message that names the keys in <code>ProviderParameters</code> that the capability template doesn't declare. Security Hub doesn't store these keys, and stores the other provider parameters. The response includes this parameter only if the request contains a key that the template doesn't declare. If Security Hub ignores the request, or if the request repeats the <code>ClientToken</code> of a previous request, the response doesn't include this parameter.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: PutProviderParametersResponse) -> dict:
    out: dict = {}
    if "message_id" in value:
        out["MessageId"] = value["message_id"]
    if "error" in value:
        out["Error"] = value["error"]
    return out


def deserialize_json(data: dict) -> PutProviderParametersResponse:
    out: PutProviderParametersResponse = {}  # type: ignore[typeddict-item]
    if data.get("MessageId") is not None:
        out["message_id"] = data["MessageId"]
    if data.get("Error") is not None:
        out["error"] = data["Error"]
    return out
