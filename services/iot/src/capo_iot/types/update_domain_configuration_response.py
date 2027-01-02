"""Generated from Smithy shape ``com.amazonaws.iot#UpdateDomainConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.domain_configuration_arn
    import capo_iot.types.reserved_domain_configuration_name


class UpdateDomainConfigurationResponse(TypedDict, closed=True):
    domain_configuration_name: NotRequired[
        "capo_iot.types.reserved_domain_configuration_name.ReservedDomainConfigurationName"
    ]
    """<p>The name of the domain configuration that was updated.</p>"""
    domain_configuration_arn: NotRequired[
        "capo_iot.types.domain_configuration_arn.DomainConfigurationArn"
    ]
    """<p>The ARN of the domain configuration that was updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateDomainConfigurationResponse:
    out: UpdateDomainConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("domainConfigurationName") is not None:
        out["domain_configuration_name"] = data["domainConfigurationName"]
    if data.get("domainConfigurationArn") is not None:
        out["domain_configuration_arn"] = data["domainConfigurationArn"]
    return out
