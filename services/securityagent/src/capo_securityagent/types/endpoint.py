"""Generated from Smithy shape ``com.amazonaws.securityagent#Endpoint``."""

from typing_extensions import NotRequired, TypedDict


class Endpoint(TypedDict, closed=True):
    uri: NotRequired["str"]
    """<p>The URI of the endpoint.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Endpoint) -> dict:
    out: dict = {}
    if "uri" in value:
        out["uri"] = value["uri"]
    return out


def _deserialize_json(data: dict) -> Endpoint:
    out: Endpoint = {}  # type: ignore[typeddict-item]
    if data.get("uri") is not None:
        out["uri"] = data["uri"]
    return out
