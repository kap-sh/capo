"""Generated from Smithy shape ``com.amazonaws.customerprofiles#PutProfileObjectRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.name
    import capo_customer_profiles.types.stringified_json
    import capo_customer_profiles.types.type_name


class PutProfileObjectRequest(TypedDict, closed=True):
    object_type_name: "capo_customer_profiles.types.type_name.typeName"
    """<p>The name of the profile object type.</p>"""
    object: "capo_customer_profiles.types.stringified_json.stringifiedJson"
    """<p>A string that is serialized from a JSON object.</p>"""
    domain_name: "capo_customer_profiles.types.name.name"
    """<p>The unique name of the domain.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PutProfileObjectRequest) -> dict:
    out: dict = {}
    out["ObjectTypeName"] = value["object_type_name"]
    out["Object"] = value["object"]
    return out


def _redact_sensitive(value: PutProfileObjectRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "object" in value:
        out["object"] = "*** Sensitive Data Redacted ***"
    return out
