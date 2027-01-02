"""Generated from Smithy shape ``com.amazonaws.customerprofiles#DeleteWorkflowRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.name
    import capo_customer_profiles.types.string1_to255


class DeleteWorkflowRequest(TypedDict, closed=True):
    domain_name: "capo_customer_profiles.types.name.name"
    """<p>The unique name of the domain.</p>"""
    workflow_id: "capo_customer_profiles.types.string1_to255.string1To255"
    """<p>Unique identifier for the workflow.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteWorkflowRequest) -> dict:
    out: dict = {}
    return out
