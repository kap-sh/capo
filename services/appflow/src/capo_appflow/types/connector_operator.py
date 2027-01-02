"""Generated from Smithy shape ``com.amazonaws.appflow#ConnectorOperator``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appflow.types.amplitude_connector_operator
    import capo_appflow.types.datadog_connector_operator
    import capo_appflow.types.dynatrace_connector_operator
    import capo_appflow.types.google_analytics_connector_operator
    import capo_appflow.types.infor_nexus_connector_operator
    import capo_appflow.types.marketo_connector_operator
    import capo_appflow.types.operator
    import capo_appflow.types.pardot_connector_operator
    import capo_appflow.types.s3_connector_operator
    import capo_appflow.types.salesforce_connector_operator
    import capo_appflow.types.sapo_data_connector_operator
    import capo_appflow.types.service_now_connector_operator
    import capo_appflow.types.singular_connector_operator
    import capo_appflow.types.slack_connector_operator
    import capo_appflow.types.trendmicro_connector_operator
    import capo_appflow.types.veeva_connector_operator
    import capo_appflow.types.zendesk_connector_operator


class ConnectorOperator(TypedDict, closed=True):
    amplitude: NotRequired[
        "capo_appflow.types.amplitude_connector_operator.AmplitudeConnectorOperator"
    ]
    """<p> The operation to be performed on the provided Amplitude source fields. </p>"""
    datadog: NotRequired[
        "capo_appflow.types.datadog_connector_operator.DatadogConnectorOperator"
    ]
    """<p> The operation to be performed on the provided Datadog source fields. </p>"""
    dynatrace: NotRequired[
        "capo_appflow.types.dynatrace_connector_operator.DynatraceConnectorOperator"
    ]
    """<p> The operation to be performed on the provided Dynatrace source fields. </p>"""
    google_analytics: NotRequired[
        "capo_appflow.types.google_analytics_connector_operator.GoogleAnalyticsConnectorOperator"
    ]
    """<p> The operation to be performed on the provided Google Analytics source fields. </p>"""
    infor_nexus: NotRequired[
        "capo_appflow.types.infor_nexus_connector_operator.InforNexusConnectorOperator"
    ]
    """<p> The operation to be performed on the provided Infor Nexus source fields. </p>"""
    marketo: NotRequired[
        "capo_appflow.types.marketo_connector_operator.MarketoConnectorOperator"
    ]
    """<p> The operation to be performed on the provided Marketo source fields. </p>"""
    s3: NotRequired["capo_appflow.types.s3_connector_operator.S3ConnectorOperator"]
    """<p> The operation to be performed on the provided Amazon S3 source fields. </p>"""
    salesforce: NotRequired[
        "capo_appflow.types.salesforce_connector_operator.SalesforceConnectorOperator"
    ]
    """<p> The operation to be performed on the provided Salesforce source fields. </p>"""
    service_now: NotRequired[
        "capo_appflow.types.service_now_connector_operator.ServiceNowConnectorOperator"
    ]
    """<p> The operation to be performed on the provided ServiceNow source fields. </p>"""
    singular: NotRequired[
        "capo_appflow.types.singular_connector_operator.SingularConnectorOperator"
    ]
    """<p> The operation to be performed on the provided Singular source fields. </p>"""
    slack: NotRequired[
        "capo_appflow.types.slack_connector_operator.SlackConnectorOperator"
    ]
    """<p> The operation to be performed on the provided Slack source fields. </p>"""
    trendmicro: NotRequired[
        "capo_appflow.types.trendmicro_connector_operator.TrendmicroConnectorOperator"
    ]
    """<p> The operation to be performed on the provided Trend Micro source fields. </p>"""
    veeva: NotRequired[
        "capo_appflow.types.veeva_connector_operator.VeevaConnectorOperator"
    ]
    """<p> The operation to be performed on the provided Veeva source fields. </p>"""
    zendesk: NotRequired[
        "capo_appflow.types.zendesk_connector_operator.ZendeskConnectorOperator"
    ]
    """<p> The operation to be performed on the provided Zendesk source fields. </p>"""
    sapo_data: NotRequired[
        "capo_appflow.types.sapo_data_connector_operator.SAPODataConnectorOperator"
    ]
    """<p> The operation to be performed on the provided SAPOData source fields. </p>"""
    custom_connector: NotRequired["capo_appflow.types.operator.Operator"]
    """<p>Operators supported by the custom connector.</p>"""
    pardot: NotRequired[
        "capo_appflow.types.pardot_connector_operator.PardotConnectorOperator"
    ]
    """<p>The operation to be performed on the provided Salesforce Pardot source fields.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ConnectorOperator) -> dict:
    out: dict = {}
    if "amplitude" in value:
        import capo_appflow.types.amplitude_connector_operator

        out["Amplitude"] = (
            capo_appflow.types.amplitude_connector_operator._serialize_json(
                value["amplitude"]
            )
        )
    if "datadog" in value:
        import capo_appflow.types.datadog_connector_operator

        out["Datadog"] = capo_appflow.types.datadog_connector_operator._serialize_json(
            value["datadog"]
        )
    if "dynatrace" in value:
        import capo_appflow.types.dynatrace_connector_operator

        out["Dynatrace"] = (
            capo_appflow.types.dynatrace_connector_operator._serialize_json(
                value["dynatrace"]
            )
        )
    if "google_analytics" in value:
        import capo_appflow.types.google_analytics_connector_operator

        out["GoogleAnalytics"] = (
            capo_appflow.types.google_analytics_connector_operator._serialize_json(
                value["google_analytics"]
            )
        )
    if "infor_nexus" in value:
        import capo_appflow.types.infor_nexus_connector_operator

        out["InforNexus"] = (
            capo_appflow.types.infor_nexus_connector_operator._serialize_json(
                value["infor_nexus"]
            )
        )
    if "marketo" in value:
        import capo_appflow.types.marketo_connector_operator

        out["Marketo"] = capo_appflow.types.marketo_connector_operator._serialize_json(
            value["marketo"]
        )
    if "s3" in value:
        import capo_appflow.types.s3_connector_operator

        out["S3"] = capo_appflow.types.s3_connector_operator._serialize_json(
            value["s3"]
        )
    if "salesforce" in value:
        import capo_appflow.types.salesforce_connector_operator

        out["Salesforce"] = (
            capo_appflow.types.salesforce_connector_operator._serialize_json(
                value["salesforce"]
            )
        )
    if "service_now" in value:
        import capo_appflow.types.service_now_connector_operator

        out["ServiceNow"] = (
            capo_appflow.types.service_now_connector_operator._serialize_json(
                value["service_now"]
            )
        )
    if "singular" in value:
        import capo_appflow.types.singular_connector_operator

        out["Singular"] = (
            capo_appflow.types.singular_connector_operator._serialize_json(
                value["singular"]
            )
        )
    if "slack" in value:
        import capo_appflow.types.slack_connector_operator

        out["Slack"] = capo_appflow.types.slack_connector_operator._serialize_json(
            value["slack"]
        )
    if "trendmicro" in value:
        import capo_appflow.types.trendmicro_connector_operator

        out["Trendmicro"] = (
            capo_appflow.types.trendmicro_connector_operator._serialize_json(
                value["trendmicro"]
            )
        )
    if "veeva" in value:
        import capo_appflow.types.veeva_connector_operator

        out["Veeva"] = capo_appflow.types.veeva_connector_operator._serialize_json(
            value["veeva"]
        )
    if "zendesk" in value:
        import capo_appflow.types.zendesk_connector_operator

        out["Zendesk"] = capo_appflow.types.zendesk_connector_operator._serialize_json(
            value["zendesk"]
        )
    if "sapo_data" in value:
        import capo_appflow.types.sapo_data_connector_operator

        out["SAPOData"] = (
            capo_appflow.types.sapo_data_connector_operator._serialize_json(
                value["sapo_data"]
            )
        )
    if "custom_connector" in value:
        import capo_appflow.types.operator

        out["CustomConnector"] = capo_appflow.types.operator._serialize_json(
            value["custom_connector"]
        )
    if "pardot" in value:
        import capo_appflow.types.pardot_connector_operator

        out["Pardot"] = capo_appflow.types.pardot_connector_operator._serialize_json(
            value["pardot"]
        )
    return out


def _deserialize_json(data: dict) -> ConnectorOperator:
    out: ConnectorOperator = {}  # type: ignore[typeddict-item]
    if data.get("Amplitude") is not None:
        import capo_appflow.types.amplitude_connector_operator

        out["amplitude"] = (
            capo_appflow.types.amplitude_connector_operator._deserialize_json(
                data["Amplitude"]
            )
        )
    if data.get("Datadog") is not None:
        import capo_appflow.types.datadog_connector_operator

        out["datadog"] = (
            capo_appflow.types.datadog_connector_operator._deserialize_json(
                data["Datadog"]
            )
        )
    if data.get("Dynatrace") is not None:
        import capo_appflow.types.dynatrace_connector_operator

        out["dynatrace"] = (
            capo_appflow.types.dynatrace_connector_operator._deserialize_json(
                data["Dynatrace"]
            )
        )
    if data.get("GoogleAnalytics") is not None:
        import capo_appflow.types.google_analytics_connector_operator

        out["google_analytics"] = (
            capo_appflow.types.google_analytics_connector_operator._deserialize_json(
                data["GoogleAnalytics"]
            )
        )
    if data.get("InforNexus") is not None:
        import capo_appflow.types.infor_nexus_connector_operator

        out["infor_nexus"] = (
            capo_appflow.types.infor_nexus_connector_operator._deserialize_json(
                data["InforNexus"]
            )
        )
    if data.get("Marketo") is not None:
        import capo_appflow.types.marketo_connector_operator

        out["marketo"] = (
            capo_appflow.types.marketo_connector_operator._deserialize_json(
                data["Marketo"]
            )
        )
    if data.get("S3") is not None:
        import capo_appflow.types.s3_connector_operator

        out["s3"] = capo_appflow.types.s3_connector_operator._deserialize_json(
            data["S3"]
        )
    if data.get("Salesforce") is not None:
        import capo_appflow.types.salesforce_connector_operator

        out["salesforce"] = (
            capo_appflow.types.salesforce_connector_operator._deserialize_json(
                data["Salesforce"]
            )
        )
    if data.get("ServiceNow") is not None:
        import capo_appflow.types.service_now_connector_operator

        out["service_now"] = (
            capo_appflow.types.service_now_connector_operator._deserialize_json(
                data["ServiceNow"]
            )
        )
    if data.get("Singular") is not None:
        import capo_appflow.types.singular_connector_operator

        out["singular"] = (
            capo_appflow.types.singular_connector_operator._deserialize_json(
                data["Singular"]
            )
        )
    if data.get("Slack") is not None:
        import capo_appflow.types.slack_connector_operator

        out["slack"] = capo_appflow.types.slack_connector_operator._deserialize_json(
            data["Slack"]
        )
    if data.get("Trendmicro") is not None:
        import capo_appflow.types.trendmicro_connector_operator

        out["trendmicro"] = (
            capo_appflow.types.trendmicro_connector_operator._deserialize_json(
                data["Trendmicro"]
            )
        )
    if data.get("Veeva") is not None:
        import capo_appflow.types.veeva_connector_operator

        out["veeva"] = capo_appflow.types.veeva_connector_operator._deserialize_json(
            data["Veeva"]
        )
    if data.get("Zendesk") is not None:
        import capo_appflow.types.zendesk_connector_operator

        out["zendesk"] = (
            capo_appflow.types.zendesk_connector_operator._deserialize_json(
                data["Zendesk"]
            )
        )
    if data.get("SAPOData") is not None:
        import capo_appflow.types.sapo_data_connector_operator

        out["sapo_data"] = (
            capo_appflow.types.sapo_data_connector_operator._deserialize_json(
                data["SAPOData"]
            )
        )
    if data.get("CustomConnector") is not None:
        import capo_appflow.types.operator

        out["custom_connector"] = capo_appflow.types.operator._deserialize_json(
            data["CustomConnector"]
        )
    if data.get("Pardot") is not None:
        import capo_appflow.types.pardot_connector_operator

        out["pardot"] = capo_appflow.types.pardot_connector_operator._deserialize_json(
            data["Pardot"]
        )
    return out
