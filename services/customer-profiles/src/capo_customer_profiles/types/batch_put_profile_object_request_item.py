"""Generated from Smithy shape ``com.amazonaws.customerprofiles#BatchPutProfileObjectRequestItem``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.name
    import capo_customer_profiles.types.stringified_json


class BatchPutProfileObjectRequestItem(TypedDict, closed=True):
    id: "capo_customer_profiles.types.name.name"
    """<p>A unique identifier for this item in the batch request. Used to correlate items in the response.</p>"""
    object: "capo_customer_profiles.types.stringified_json.stringifiedJson"
    """<p>A string that is serialized from a JSON object.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BatchPutProfileObjectRequestItem) -> dict:
    out: dict = {}
    out["Id"] = value["id"]
    out["Object"] = value["object"]
    return out


def _redact_sensitive(value: BatchPutProfileObjectRequestItem) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "object" in value:
        out["object"] = "*** Sensitive Data Redacted ***"
    return out
