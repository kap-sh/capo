"""Generated from Smithy shape ``com.amazonaws.connect#GetContactAttributesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connect.types.contact_id
    import capo_connect.types.instance_id


class GetContactAttributesRequest(TypedDict, closed=True):
    instance_id: "capo_connect.types.instance_id.InstanceId"
    """<p>The identifier of the Connect Customer instance.</p>"""
    initial_contact_id: "capo_connect.types.contact_id.ContactId"
    """<p>The identifier of the initial contact.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetContactAttributesRequest) -> dict:
    out: dict = {}
    return out
