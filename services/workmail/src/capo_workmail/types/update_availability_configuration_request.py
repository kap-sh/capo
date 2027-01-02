"""Generated from Smithy shape ``com.amazonaws.workmail#UpdateAvailabilityConfigurationRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workmail.types.domain_name
    import capo_workmail.types.ews_availability_provider
    import capo_workmail.types.lambda_availability_provider
    import capo_workmail.types.organization_id


class UpdateAvailabilityConfigurationRequest(TypedDict, closed=True):
    organization_id: "capo_workmail.types.organization_id.OrganizationId"
    """<p>The WorkMail organization for which the <code>AvailabilityConfiguration</code> will be updated.</p>"""
    domain_name: "capo_workmail.types.domain_name.DomainName"
    """<p>The domain to which the provider applies the availability configuration.</p>"""
    ews_provider: NotRequired[
        "capo_workmail.types.ews_availability_provider.EwsAvailabilityProvider"
    ]
    """<p>The EWS availability provider definition. The request must contain exactly one provider definition, either <code>EwsProvider</code> or <code>LambdaProvider</code>. The previously stored provider will be overridden by the one provided.</p>"""
    lambda_provider: NotRequired[
        "capo_workmail.types.lambda_availability_provider.LambdaAvailabilityProvider"
    ]
    """<p>The Lambda availability provider definition. The request must contain exactly one provider definition, either <code>EwsProvider</code> or <code>LambdaProvider</code>. The previously stored provider will be overridden by the one provided.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateAvailabilityConfigurationRequest) -> dict:
    out: dict = {}
    out["OrganizationId"] = value["organization_id"]
    out["DomainName"] = value["domain_name"]
    if "ews_provider" in value:
        import capo_workmail.types.ews_availability_provider

        out["EwsProvider"] = (
            capo_workmail.types.ews_availability_provider._serialize_aws_json_1_1(
                value["ews_provider"]
            )
        )
    if "lambda_provider" in value:
        import capo_workmail.types.lambda_availability_provider

        out["LambdaProvider"] = (
            capo_workmail.types.lambda_availability_provider._serialize_aws_json_1_1(
                value["lambda_provider"]
            )
        )
    return out


def _redact_sensitive(value: UpdateAvailabilityConfigurationRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "ews_provider" in value:
        import capo_workmail.types.ews_availability_provider

        out["ews_provider"] = (
            capo_workmail.types.ews_availability_provider._redact_sensitive(
                value["ews_provider"]
            )
        )
    return out
