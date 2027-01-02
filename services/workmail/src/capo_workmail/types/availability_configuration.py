"""Generated from Smithy shape ``com.amazonaws.workmail#AvailabilityConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workmail.types.availability_provider_type
    import capo_workmail.types.domain_name
    import capo_workmail.types.lambda_availability_provider
    import capo_workmail.types.redacted_ews_availability_provider
    import capo_workmail.types.timestamp


class AvailabilityConfiguration(TypedDict, closed=True):
    domain_name: NotRequired["capo_workmail.types.domain_name.DomainName"]
    """<p>Displays the domain to which the provider applies.</p>"""
    provider_type: NotRequired[
        "capo_workmail.types.availability_provider_type.AvailabilityProviderType"
    ]
    """<p>Displays the provider type that applies to this domain.</p>"""
    ews_provider: NotRequired[
        "capo_workmail.types.redacted_ews_availability_provider.RedactedEwsAvailabilityProvider"
    ]
    """<p>If <code>ProviderType</code> is <code>EWS</code>, then this field contains <code>RedactedEwsAvailabilityProvider</code>. Otherwise, it is not required.</p>"""
    lambda_provider: NotRequired[
        "capo_workmail.types.lambda_availability_provider.LambdaAvailabilityProvider"
    ]
    """<p>If ProviderType is <code>LAMBDA</code> then this field contains <code>LambdaAvailabilityProvider</code>. Otherwise, it is not required.</p>"""
    date_created: NotRequired["capo_workmail.types.timestamp.Timestamp"]
    """<p>The date and time at which the availability configuration was created.</p>"""
    date_modified: NotRequired["capo_workmail.types.timestamp.Timestamp"]
    """<p>The date and time at which the availability configuration was last modified.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AvailabilityConfiguration:
    out: AvailabilityConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("DomainName") is not None:
        out["domain_name"] = data["DomainName"]
    if data.get("ProviderType") is not None:
        import capo_workmail.types.availability_provider_type

        out["provider_type"] = (
            capo_workmail.types.availability_provider_type._deserialize_aws_json_1_1(
                data["ProviderType"]
            )
        )
    if data.get("EwsProvider") is not None:
        import capo_workmail.types.redacted_ews_availability_provider

        out["ews_provider"] = (
            capo_workmail.types.redacted_ews_availability_provider._deserialize_aws_json_1_1(
                data["EwsProvider"]
            )
        )
    if data.get("LambdaProvider") is not None:
        import capo_workmail.types.lambda_availability_provider

        out["lambda_provider"] = (
            capo_workmail.types.lambda_availability_provider._deserialize_aws_json_1_1(
                data["LambdaProvider"]
            )
        )
    if data.get("DateCreated") is not None:
        import capo_workmail.types.timestamp

        out["date_created"] = capo_workmail.types.timestamp._deserialize_aws_json_1_1(
            data["DateCreated"]
        )
    if data.get("DateModified") is not None:
        import capo_workmail.types.timestamp

        out["date_modified"] = capo_workmail.types.timestamp._deserialize_aws_json_1_1(
            data["DateModified"]
        )
    return out
