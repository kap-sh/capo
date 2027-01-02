"""Generated from Smithy shape ``com.amazonaws.customerprofiles#SourceConnectorProperties``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.marketo_source_properties
    import capo_customer_profiles.types.s3_source_properties
    import capo_customer_profiles.types.salesforce_source_properties
    import capo_customer_profiles.types.service_now_source_properties
    import capo_customer_profiles.types.zendesk_source_properties


class SourceConnectorProperties(TypedDict, closed=True):
    marketo: NotRequired[
        "capo_customer_profiles.types.marketo_source_properties.MarketoSourceProperties"
    ]
    """<p>The properties that are applied when Marketo is being used as a source.</p>"""
    s3: NotRequired[
        "capo_customer_profiles.types.s3_source_properties.S3SourceProperties"
    ]
    """<p>The properties that are applied when Amazon S3 is being used as the flow source.</p>"""
    salesforce: NotRequired[
        "capo_customer_profiles.types.salesforce_source_properties.SalesforceSourceProperties"
    ]
    """<p>The properties that are applied when Salesforce is being used as a source.</p>"""
    service_now: NotRequired[
        "capo_customer_profiles.types.service_now_source_properties.ServiceNowSourceProperties"
    ]
    """<p>The properties that are applied when ServiceNow is being used as a source.</p>"""
    zendesk: NotRequired[
        "capo_customer_profiles.types.zendesk_source_properties.ZendeskSourceProperties"
    ]
    """<p>The properties that are applied when using Zendesk as a flow source.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SourceConnectorProperties) -> dict:
    out: dict = {}
    if "marketo" in value:
        import capo_customer_profiles.types.marketo_source_properties

        out["Marketo"] = (
            capo_customer_profiles.types.marketo_source_properties._serialize_json(
                value["marketo"]
            )
        )
    if "s3" in value:
        import capo_customer_profiles.types.s3_source_properties

        out["S3"] = capo_customer_profiles.types.s3_source_properties._serialize_json(
            value["s3"]
        )
    if "salesforce" in value:
        import capo_customer_profiles.types.salesforce_source_properties

        out["Salesforce"] = (
            capo_customer_profiles.types.salesforce_source_properties._serialize_json(
                value["salesforce"]
            )
        )
    if "service_now" in value:
        import capo_customer_profiles.types.service_now_source_properties

        out["ServiceNow"] = (
            capo_customer_profiles.types.service_now_source_properties._serialize_json(
                value["service_now"]
            )
        )
    if "zendesk" in value:
        import capo_customer_profiles.types.zendesk_source_properties

        out["Zendesk"] = (
            capo_customer_profiles.types.zendesk_source_properties._serialize_json(
                value["zendesk"]
            )
        )
    return out
