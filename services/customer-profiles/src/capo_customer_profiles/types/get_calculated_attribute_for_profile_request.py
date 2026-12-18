"""Generated from Smithy shape ``com.amazonaws.customerprofiles#GetCalculatedAttributeForProfileRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.name
    import capo_customer_profiles.types.type_name
    import capo_customer_profiles.types.uuid


class GetCalculatedAttributeForProfileRequest(TypedDict, closed=True):
    domain_name: "capo_customer_profiles.types.name.name"
    """<p>The unique name of the domain.</p>"""
    profile_id: "capo_customer_profiles.types.uuid.uuid"
    """<p>The unique identifier of a customer profile.</p>"""
    calculated_attribute_name: "capo_customer_profiles.types.type_name.typeName"
    """<p>The unique name of the calculated attribute.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetCalculatedAttributeForProfileRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetCalculatedAttributeForProfileRequest:
    out: GetCalculatedAttributeForProfileRequest = {}  # type: ignore[typeddict-item]
    if data.get("DomainName") is not None:
        out["domain_name"] = data["DomainName"]
    else:
        out["domain_name"] = ""
    if data.get("ProfileId") is not None:
        out["profile_id"] = data["ProfileId"]
    else:
        out["profile_id"] = ""
    if data.get("CalculatedAttributeName") is not None:
        out["calculated_attribute_name"] = data["CalculatedAttributeName"]
    else:
        out["calculated_attribute_name"] = ""
    return out
