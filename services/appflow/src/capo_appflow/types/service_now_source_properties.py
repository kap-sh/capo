"""Generated from Smithy shape ``com.amazonaws.appflow#ServiceNowSourceProperties``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appflow.types.object


class ServiceNowSourceProperties(TypedDict, closed=True):
    object: "capo_appflow.types.object.Object"
    """<p> The object specified in the ServiceNow flow source. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ServiceNowSourceProperties) -> dict:
    out: dict = {}
    out["object"] = value["object"]
    return out


def _deserialize_json(data: dict) -> ServiceNowSourceProperties:
    out: ServiceNowSourceProperties = {}  # type: ignore[typeddict-item]
    if data.get("object") is not None:
        out["object"] = data["object"]
    else:
        out["object"] = ""
    return out
