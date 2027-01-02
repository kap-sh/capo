"""Generated from Smithy shape ``com.amazonaws.customerprofiles#GetProfileObjectTypeTemplateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.name


class GetProfileObjectTypeTemplateRequest(TypedDict, closed=True):
    template_id: "capo_customer_profiles.types.name.name"
    """<p>A unique identifier for the object template.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetProfileObjectTypeTemplateRequest) -> dict:
    out: dict = {}
    return out
