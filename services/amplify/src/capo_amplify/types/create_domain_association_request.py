"""Generated from Smithy shape ``com.amazonaws.amplify#CreateDomainAssociationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplify.types.app_id
    import capo_amplify.types.auto_sub_domain_creation_patterns
    import capo_amplify.types.auto_sub_domain_iam_role
    import capo_amplify.types.certificate_settings
    import capo_amplify.types.domain_name
    import capo_amplify.types.enable_auto_sub_domain
    import capo_amplify.types.sub_domain_settings


class CreateDomainAssociationRequest(TypedDict, closed=True):
    app_id: "capo_amplify.types.app_id.AppId"
    """<p> The unique ID for an Amplify app. </p>"""
    domain_name: "capo_amplify.types.domain_name.DomainName"
    """<p> The domain name for the domain association. </p>"""
    enable_auto_sub_domain: NotRequired[
        "capo_amplify.types.enable_auto_sub_domain.EnableAutoSubDomain"
    ]
    """<p> Enables the automated creation of subdomains for branches. </p>"""
    sub_domain_settings: "capo_amplify.types.sub_domain_settings.SubDomainSettings"
    """<p> The setting for the subdomain. </p>"""
    auto_sub_domain_creation_patterns: NotRequired[
        "capo_amplify.types.auto_sub_domain_creation_patterns.AutoSubDomainCreationPatterns"
    ]
    """<p> Sets the branch patterns for automatic subdomain creation. </p>"""
    auto_sub_domain_iam_role: NotRequired[
        "capo_amplify.types.auto_sub_domain_iam_role.AutoSubDomainIAMRole"
    ]
    """<p> The required AWS Identity and Access Management (IAM) service role for the Amazon Resource Name (ARN) for automatically creating subdomains. </p>"""
    certificate_settings: NotRequired[
        "capo_amplify.types.certificate_settings.CertificateSettings"
    ]
    """<p>The type of SSL/TLS certificate to use for your custom domain. If you don't specify a certificate type, Amplify uses the default certificate that it provisions and manages for you.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateDomainAssociationRequest) -> dict:
    out: dict = {}
    out["domainName"] = value["domain_name"]
    if "enable_auto_sub_domain" in value:
        out["enableAutoSubDomain"] = value["enable_auto_sub_domain"]
    import capo_amplify.types.sub_domain_settings

    out["subDomainSettings"] = capo_amplify.types.sub_domain_settings._serialize_json(
        value["sub_domain_settings"]
    )
    if "auto_sub_domain_creation_patterns" in value:
        import capo_amplify.types.auto_sub_domain_creation_patterns

        out["autoSubDomainCreationPatterns"] = (
            capo_amplify.types.auto_sub_domain_creation_patterns._serialize_json(
                value["auto_sub_domain_creation_patterns"]
            )
        )
    if "auto_sub_domain_iam_role" in value:
        out["autoSubDomainIAMRole"] = value["auto_sub_domain_iam_role"]
    if "certificate_settings" in value:
        import capo_amplify.types.certificate_settings

        out["certificateSettings"] = (
            capo_amplify.types.certificate_settings._serialize_json(
                value["certificate_settings"]
            )
        )
    return out
