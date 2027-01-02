"""Generated from Smithy shape ``com.amazonaws.neptunedata#GremlinQueryStatusAttributes``."""

from typing_extensions import NotRequired, TypedDict


class GremlinQueryStatusAttributes(TypedDict, closed=True):
    message: NotRequired["str"]
    """<p>The status message.</p>"""
    code: NotRequired["int"]
    """<p>The HTTP response code returned fro the Gremlin query request..</p>"""
    attributes: NotRequired["object"]
    """<p>Attributes of the Gremlin query status.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GremlinQueryStatusAttributes:
    out: GremlinQueryStatusAttributes = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    if data.get("code") is not None:
        out["code"] = data["code"]
    if data.get("attributes") is not None:
        out["attributes"] = data["attributes"]
    return out
