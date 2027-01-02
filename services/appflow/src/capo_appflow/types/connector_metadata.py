"""Generated from Smithy shape ``com.amazonaws.appflow#ConnectorMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appflow.types.amplitude_metadata
    import capo_appflow.types.customer_profiles_metadata
    import capo_appflow.types.datadog_metadata
    import capo_appflow.types.dynatrace_metadata
    import capo_appflow.types.event_bridge_metadata
    import capo_appflow.types.google_analytics_metadata
    import capo_appflow.types.honeycode_metadata
    import capo_appflow.types.infor_nexus_metadata
    import capo_appflow.types.marketo_metadata
    import capo_appflow.types.pardot_metadata
    import capo_appflow.types.redshift_metadata
    import capo_appflow.types.s3_metadata
    import capo_appflow.types.salesforce_metadata
    import capo_appflow.types.sapo_data_metadata
    import capo_appflow.types.service_now_metadata
    import capo_appflow.types.singular_metadata
    import capo_appflow.types.slack_metadata
    import capo_appflow.types.snowflake_metadata
    import capo_appflow.types.trendmicro_metadata
    import capo_appflow.types.upsolver_metadata
    import capo_appflow.types.veeva_metadata
    import capo_appflow.types.zendesk_metadata


class ConnectorMetadata(TypedDict, closed=True):
    amplitude: NotRequired["capo_appflow.types.amplitude_metadata.AmplitudeMetadata"]
    """<p> The connector metadata specific to Amplitude. </p>"""
    datadog: NotRequired["capo_appflow.types.datadog_metadata.DatadogMetadata"]
    """<p> The connector metadata specific to Datadog. </p>"""
    dynatrace: NotRequired["capo_appflow.types.dynatrace_metadata.DynatraceMetadata"]
    """<p> The connector metadata specific to Dynatrace. </p>"""
    google_analytics: NotRequired[
        "capo_appflow.types.google_analytics_metadata.GoogleAnalyticsMetadata"
    ]
    """<p> The connector metadata specific to Google Analytics. </p>"""
    infor_nexus: NotRequired[
        "capo_appflow.types.infor_nexus_metadata.InforNexusMetadata"
    ]
    """<p> The connector metadata specific to Infor Nexus. </p>"""
    marketo: NotRequired["capo_appflow.types.marketo_metadata.MarketoMetadata"]
    """<p> The connector metadata specific to Marketo. </p>"""
    redshift: NotRequired["capo_appflow.types.redshift_metadata.RedshiftMetadata"]
    """<p> The connector metadata specific to Amazon Redshift. </p>"""
    s3: NotRequired["capo_appflow.types.s3_metadata.S3Metadata"]
    """<p> The connector metadata specific to Amazon S3. </p>"""
    salesforce: NotRequired["capo_appflow.types.salesforce_metadata.SalesforceMetadata"]
    """<p> The connector metadata specific to Salesforce. </p>"""
    service_now: NotRequired[
        "capo_appflow.types.service_now_metadata.ServiceNowMetadata"
    ]
    """<p> The connector metadata specific to ServiceNow. </p>"""
    singular: NotRequired["capo_appflow.types.singular_metadata.SingularMetadata"]
    """<p> The connector metadata specific to Singular. </p>"""
    slack: NotRequired["capo_appflow.types.slack_metadata.SlackMetadata"]
    """<p> The connector metadata specific to Slack. </p>"""
    snowflake: NotRequired["capo_appflow.types.snowflake_metadata.SnowflakeMetadata"]
    """<p> The connector metadata specific to Snowflake. </p>"""
    trendmicro: NotRequired["capo_appflow.types.trendmicro_metadata.TrendmicroMetadata"]
    """<p> The connector metadata specific to Trend Micro. </p>"""
    veeva: NotRequired["capo_appflow.types.veeva_metadata.VeevaMetadata"]
    """<p> The connector metadata specific to Veeva. </p>"""
    zendesk: NotRequired["capo_appflow.types.zendesk_metadata.ZendeskMetadata"]
    """<p> The connector metadata specific to Zendesk. </p>"""
    event_bridge: NotRequired[
        "capo_appflow.types.event_bridge_metadata.EventBridgeMetadata"
    ]
    """<p> The connector metadata specific to Amazon EventBridge. </p>"""
    upsolver: NotRequired["capo_appflow.types.upsolver_metadata.UpsolverMetadata"]
    """<p> The connector metadata specific to Upsolver. </p>"""
    customer_profiles: NotRequired[
        "capo_appflow.types.customer_profiles_metadata.CustomerProfilesMetadata"
    ]
    """<p> The connector metadata specific to Connect Customer Customer Profiles. </p>"""
    honeycode: NotRequired["capo_appflow.types.honeycode_metadata.HoneycodeMetadata"]
    """<p> The connector metadata specific to Amazon Honeycode. </p>"""
    sapo_data: NotRequired["capo_appflow.types.sapo_data_metadata.SAPODataMetadata"]
    pardot: NotRequired["capo_appflow.types.pardot_metadata.PardotMetadata"]
    """<p>The connector metadata specific to Salesforce Pardot.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ConnectorMetadata:
    out: ConnectorMetadata = {}  # type: ignore[typeddict-item]
    if data.get("Amplitude") is not None:
        import capo_appflow.types.amplitude_metadata

        out["amplitude"] = capo_appflow.types.amplitude_metadata._deserialize_json(
            data["Amplitude"]
        )
    if data.get("Datadog") is not None:
        import capo_appflow.types.datadog_metadata

        out["datadog"] = capo_appflow.types.datadog_metadata._deserialize_json(
            data["Datadog"]
        )
    if data.get("Dynatrace") is not None:
        import capo_appflow.types.dynatrace_metadata

        out["dynatrace"] = capo_appflow.types.dynatrace_metadata._deserialize_json(
            data["Dynatrace"]
        )
    if data.get("GoogleAnalytics") is not None:
        import capo_appflow.types.google_analytics_metadata

        out["google_analytics"] = (
            capo_appflow.types.google_analytics_metadata._deserialize_json(
                data["GoogleAnalytics"]
            )
        )
    if data.get("InforNexus") is not None:
        import capo_appflow.types.infor_nexus_metadata

        out["infor_nexus"] = capo_appflow.types.infor_nexus_metadata._deserialize_json(
            data["InforNexus"]
        )
    if data.get("Marketo") is not None:
        import capo_appflow.types.marketo_metadata

        out["marketo"] = capo_appflow.types.marketo_metadata._deserialize_json(
            data["Marketo"]
        )
    if data.get("Redshift") is not None:
        import capo_appflow.types.redshift_metadata

        out["redshift"] = capo_appflow.types.redshift_metadata._deserialize_json(
            data["Redshift"]
        )
    if data.get("S3") is not None:
        import capo_appflow.types.s3_metadata

        out["s3"] = capo_appflow.types.s3_metadata._deserialize_json(data["S3"])
    if data.get("Salesforce") is not None:
        import capo_appflow.types.salesforce_metadata

        out["salesforce"] = capo_appflow.types.salesforce_metadata._deserialize_json(
            data["Salesforce"]
        )
    if data.get("ServiceNow") is not None:
        import capo_appflow.types.service_now_metadata

        out["service_now"] = capo_appflow.types.service_now_metadata._deserialize_json(
            data["ServiceNow"]
        )
    if data.get("Singular") is not None:
        import capo_appflow.types.singular_metadata

        out["singular"] = capo_appflow.types.singular_metadata._deserialize_json(
            data["Singular"]
        )
    if data.get("Slack") is not None:
        import capo_appflow.types.slack_metadata

        out["slack"] = capo_appflow.types.slack_metadata._deserialize_json(
            data["Slack"]
        )
    if data.get("Snowflake") is not None:
        import capo_appflow.types.snowflake_metadata

        out["snowflake"] = capo_appflow.types.snowflake_metadata._deserialize_json(
            data["Snowflake"]
        )
    if data.get("Trendmicro") is not None:
        import capo_appflow.types.trendmicro_metadata

        out["trendmicro"] = capo_appflow.types.trendmicro_metadata._deserialize_json(
            data["Trendmicro"]
        )
    if data.get("Veeva") is not None:
        import capo_appflow.types.veeva_metadata

        out["veeva"] = capo_appflow.types.veeva_metadata._deserialize_json(
            data["Veeva"]
        )
    if data.get("Zendesk") is not None:
        import capo_appflow.types.zendesk_metadata

        out["zendesk"] = capo_appflow.types.zendesk_metadata._deserialize_json(
            data["Zendesk"]
        )
    if data.get("EventBridge") is not None:
        import capo_appflow.types.event_bridge_metadata

        out["event_bridge"] = (
            capo_appflow.types.event_bridge_metadata._deserialize_json(
                data["EventBridge"]
            )
        )
    if data.get("Upsolver") is not None:
        import capo_appflow.types.upsolver_metadata

        out["upsolver"] = capo_appflow.types.upsolver_metadata._deserialize_json(
            data["Upsolver"]
        )
    if data.get("CustomerProfiles") is not None:
        import capo_appflow.types.customer_profiles_metadata

        out["customer_profiles"] = (
            capo_appflow.types.customer_profiles_metadata._deserialize_json(
                data["CustomerProfiles"]
            )
        )
    if data.get("Honeycode") is not None:
        import capo_appflow.types.honeycode_metadata

        out["honeycode"] = capo_appflow.types.honeycode_metadata._deserialize_json(
            data["Honeycode"]
        )
    if data.get("SAPOData") is not None:
        import capo_appflow.types.sapo_data_metadata

        out["sapo_data"] = capo_appflow.types.sapo_data_metadata._deserialize_json(
            data["SAPOData"]
        )
    if data.get("Pardot") is not None:
        import capo_appflow.types.pardot_metadata

        out["pardot"] = capo_appflow.types.pardot_metadata._deserialize_json(
            data["Pardot"]
        )
    return out
