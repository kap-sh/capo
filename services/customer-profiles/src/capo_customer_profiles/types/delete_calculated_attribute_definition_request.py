"""Generated from Smithy shape ``com.amazonaws.customerprofiles#DeleteCalculatedAttributeDefinitionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.name
    import capo_customer_profiles.types.type_name


class DeleteCalculatedAttributeDefinitionRequest(TypedDict, closed=True):
    domain_name: "capo_customer_profiles.types.name.name"
    """<p>The unique name of the domain.</p>"""
    calculated_attribute_name: "capo_customer_profiles.types.type_name.typeName"
    """<p>The unique name of the calculated attribute.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteCalculatedAttributeDefinitionRequest) -> dict:
    out: dict = {}
    return out
