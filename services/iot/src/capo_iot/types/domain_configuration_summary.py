"""Generated from Smithy shape ``com.amazonaws.iot#DomainConfigurationSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.domain_configuration_arn
    import capo_iot.types.reserved_domain_configuration_name
    import capo_iot.types.service_type


class DomainConfigurationSummary(TypedDict, closed=True):
    domain_configuration_name: NotRequired[
        "capo_iot.types.reserved_domain_configuration_name.ReservedDomainConfigurationName"
    ]
    """<p>The name of the domain configuration. This value must be unique to a region.</p>"""
    domain_configuration_arn: NotRequired[
        "capo_iot.types.domain_configuration_arn.DomainConfigurationArn"
    ]
    """<p>The ARN of the domain configuration.</p>"""
    service_type: NotRequired["capo_iot.types.service_type.ServiceType"]
    """<p>The type of service delivered by the endpoint.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DomainConfigurationSummary:
    out: DomainConfigurationSummary = {}  # type: ignore[typeddict-item]
    if data.get("domainConfigurationName") is not None:
        out["domain_configuration_name"] = data["domainConfigurationName"]
    if data.get("domainConfigurationArn") is not None:
        out["domain_configuration_arn"] = data["domainConfigurationArn"]
    if data.get("serviceType") is not None:
        import capo_iot.types.service_type

        out["service_type"] = capo_iot.types.service_type._deserialize_json(
            data["serviceType"]
        )
    return out
