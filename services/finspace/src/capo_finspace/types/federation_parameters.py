"""Generated from Smithy shape ``com.amazonaws.finspace#FederationParameters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_finspace.types.attribute_map
    import capo_finspace.types.federation_provider_name
    import capo_finspace.types.saml_metadata_document
    import capo_finspace.types.url
    import capo_finspace.types.urn


class FederationParameters(TypedDict, closed=True):
    saml_metadata_document: NotRequired[
        "capo_finspace.types.saml_metadata_document.SamlMetadataDocument"
    ]
    """<p>SAML 2.0 Metadata document from identity provider (IdP).</p>"""
    saml_metadata_url: NotRequired["capo_finspace.types.url.url"]
    """<p>Provide the metadata URL from your SAML 2.0 compliant identity provider (IdP).</p>"""
    application_call_back_url: NotRequired["capo_finspace.types.url.url"]
    """<p>The redirect or sign-in URL that should be entered into the SAML 2.0 compliant identity provider configuration (IdP).</p>"""
    federation_urn: NotRequired["capo_finspace.types.urn.urn"]
    """<p>The Uniform Resource Name (URN). Also referred as Service Provider URN or Audience URI or Service Provider Entity ID.</p>"""
    federation_provider_name: NotRequired[
        "capo_finspace.types.federation_provider_name.FederationProviderName"
    ]
    """<p>Name of the identity provider (IdP).</p>"""
    attribute_map: NotRequired["capo_finspace.types.attribute_map.AttributeMap"]
    """<p>SAML attribute name and value. The name must always be <code>Email</code> and the value should be set to the attribute definition in which user email is set. For example, name would be <code>Email</code> and value <code>http://schemas.xmlsoap.org/ws/2005/05/identity/claims/emailaddress</code>. Please check your SAML 2.0 compliant identity provider (IdP) documentation for details.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: FederationParameters) -> dict:
    out: dict = {}
    if "saml_metadata_document" in value:
        out["samlMetadataDocument"] = value["saml_metadata_document"]
    if "saml_metadata_url" in value:
        out["samlMetadataURL"] = value["saml_metadata_url"]
    if "application_call_back_url" in value:
        out["applicationCallBackURL"] = value["application_call_back_url"]
    if "federation_urn" in value:
        out["federationURN"] = value["federation_urn"]
    if "federation_provider_name" in value:
        out["federationProviderName"] = value["federation_provider_name"]
    if "attribute_map" in value:
        import capo_finspace.types.attribute_map

        out["attributeMap"] = capo_finspace.types.attribute_map._serialize_json(
            value["attribute_map"]
        )
    return out


def _deserialize_json(data: dict) -> FederationParameters:
    out: FederationParameters = {}  # type: ignore[typeddict-item]
    if data.get("samlMetadataDocument") is not None:
        out["saml_metadata_document"] = data["samlMetadataDocument"]
    if data.get("samlMetadataURL") is not None:
        out["saml_metadata_url"] = data["samlMetadataURL"]
    if data.get("applicationCallBackURL") is not None:
        out["application_call_back_url"] = data["applicationCallBackURL"]
    if data.get("federationURN") is not None:
        out["federation_urn"] = data["federationURN"]
    if data.get("federationProviderName") is not None:
        out["federation_provider_name"] = data["federationProviderName"]
    if data.get("attributeMap") is not None:
        import capo_finspace.types.attribute_map

        out["attribute_map"] = capo_finspace.types.attribute_map._deserialize_json(
            data["attributeMap"]
        )
    return out
