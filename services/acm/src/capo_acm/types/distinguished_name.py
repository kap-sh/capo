"""Generated from Smithy shape ``com.amazonaws.acm#DistinguishedName``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_acm.types.custom_attribute_list
    import capo_acm.types.domain_component_list
    import capo_acm.types.string


class DistinguishedName(TypedDict, closed=True):
    common_name: NotRequired["capo_acm.types.string.String"]
    """<p>The common name (CN) attribute.</p>"""
    domain_components: NotRequired[
        "capo_acm.types.domain_component_list.DomainComponentList"
    ]
    """<p>The domain component attributes.</p>"""
    country: NotRequired["capo_acm.types.string.String"]
    """<p>The country (C) attribute.</p>"""
    custom_attributes: NotRequired[
        "capo_acm.types.custom_attribute_list.CustomAttributeList"
    ]
    """<p>A list of custom attributes in the distinguished name. Each custom attribute contains an object identifier (OID) and its corresponding value.</p>"""
    distinguished_name_qualifier: NotRequired["capo_acm.types.string.String"]
    """<p>The distinguished name qualifier attribute.</p>"""
    generation_qualifier: NotRequired["capo_acm.types.string.String"]
    """<p>The generation qualifier attribute.</p>"""
    given_name: NotRequired["capo_acm.types.string.String"]
    """<p>The given name attribute.</p>"""
    initials: NotRequired["capo_acm.types.string.String"]
    """<p>The initials attribute.</p>"""
    locality: NotRequired["capo_acm.types.string.String"]
    """<p>The locality (L) attribute.</p>"""
    organization: NotRequired["capo_acm.types.string.String"]
    """<p>The organization (O) attribute.</p>"""
    organizational_unit: NotRequired["capo_acm.types.string.String"]
    """<p>The organizational unit (OU) attribute.</p>"""
    pseudonym: NotRequired["capo_acm.types.string.String"]
    """<p>The pseudonym attribute.</p>"""
    serial_number: NotRequired["capo_acm.types.string.String"]
    """<p>The serial number attribute.</p>"""
    state: NotRequired["capo_acm.types.string.String"]
    """<p>The state or province (ST) attribute.</p>"""
    surname: NotRequired["capo_acm.types.string.String"]
    """<p>The surname attribute.</p>"""
    title: NotRequired["capo_acm.types.string.String"]
    """<p>The title attribute.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DistinguishedName:
    out: DistinguishedName = {}  # type: ignore[typeddict-item]
    if data.get("CommonName") is not None:
        out["common_name"] = data["CommonName"]
    if data.get("DomainComponents") is not None:
        import capo_acm.types.domain_component_list

        out["domain_components"] = (
            capo_acm.types.domain_component_list._deserialize_aws_json_1_1(
                data["DomainComponents"]
            )
        )
    if data.get("Country") is not None:
        out["country"] = data["Country"]
    if data.get("CustomAttributes") is not None:
        import capo_acm.types.custom_attribute_list

        out["custom_attributes"] = (
            capo_acm.types.custom_attribute_list._deserialize_aws_json_1_1(
                data["CustomAttributes"]
            )
        )
    if data.get("DistinguishedNameQualifier") is not None:
        out["distinguished_name_qualifier"] = data["DistinguishedNameQualifier"]
    if data.get("GenerationQualifier") is not None:
        out["generation_qualifier"] = data["GenerationQualifier"]
    if data.get("GivenName") is not None:
        out["given_name"] = data["GivenName"]
    if data.get("Initials") is not None:
        out["initials"] = data["Initials"]
    if data.get("Locality") is not None:
        out["locality"] = data["Locality"]
    if data.get("Organization") is not None:
        out["organization"] = data["Organization"]
    if data.get("OrganizationalUnit") is not None:
        out["organizational_unit"] = data["OrganizationalUnit"]
    if data.get("Pseudonym") is not None:
        out["pseudonym"] = data["Pseudonym"]
    if data.get("SerialNumber") is not None:
        out["serial_number"] = data["SerialNumber"]
    if data.get("State") is not None:
        out["state"] = data["State"]
    if data.get("Surname") is not None:
        out["surname"] = data["Surname"]
    if data.get("Title") is not None:
        out["title"] = data["Title"]
    return out
