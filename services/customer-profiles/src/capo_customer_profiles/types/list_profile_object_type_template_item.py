"""Generated from Smithy shape ``com.amazonaws.customerprofiles#ListProfileObjectTypeTemplateItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.name


class ListProfileObjectTypeTemplateItem(TypedDict, closed=True):
    template_id: NotRequired["capo_customer_profiles.types.name.name"]
    """<p>A unique identifier for the object template.</p>"""
    source_name: NotRequired["capo_customer_profiles.types.name.name"]
    """<p>The name of the source of the object template.</p>"""
    source_object: NotRequired["capo_customer_profiles.types.name.name"]
    """<p>The source of the object template.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListProfileObjectTypeTemplateItem:
    out: ListProfileObjectTypeTemplateItem = {}  # type: ignore[typeddict-item]
    if data.get("TemplateId") is not None:
        out["template_id"] = data["TemplateId"]
    if data.get("SourceName") is not None:
        out["source_name"] = data["SourceName"]
    if data.get("SourceObject") is not None:
        out["source_object"] = data["SourceObject"]
    return out
