"""Generated from Smithy shape ``com.amazonaws.lightsail#SetupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.certificate_provider
    import capo_lightsail.types.resource_name
    import capo_lightsail.types.setup_domain_name_list


class SetupRequest(TypedDict, closed=True):
    instance_name: NotRequired["capo_lightsail.types.resource_name.ResourceName"]
    """<p>The name of the Lightsail instance.</p>"""
    domain_names: NotRequired[
        "capo_lightsail.types.setup_domain_name_list.SetupDomainNameList"
    ]
    """<p>The name of the domain and subdomains that the SSL/TLS certificate secures.</p>"""
    certificate_provider: NotRequired[
        "capo_lightsail.types.certificate_provider.CertificateProvider"
    ]
    """<p>The Certificate Authority (CA) that issues the SSL/TLS certificate.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SetupRequest:
    out: SetupRequest = {}  # type: ignore[typeddict-item]
    if data.get("instanceName") is not None:
        out["instance_name"] = data["instanceName"]
    if data.get("domainNames") is not None:
        import capo_lightsail.types.setup_domain_name_list

        out["domain_names"] = (
            capo_lightsail.types.setup_domain_name_list._deserialize_aws_json_1_1(
                data["domainNames"]
            )
        )
    if data.get("certificateProvider") is not None:
        import capo_lightsail.types.certificate_provider

        out["certificate_provider"] = (
            capo_lightsail.types.certificate_provider._deserialize_aws_json_1_1(
                data["certificateProvider"]
            )
        )
    return out
