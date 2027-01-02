"""Generated from Smithy shape ``com.amazonaws.iot#TopicRuleDestinationConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.http_url_destination_configuration
    import capo_iot.types.influx_db_destination_configuration
    import capo_iot.types.vpc_destination_configuration


class TopicRuleDestinationConfiguration(TypedDict, closed=True):
    http_url_configuration: NotRequired[
        "capo_iot.types.http_url_destination_configuration.HttpUrlDestinationConfiguration"
    ]
    """<p>Configuration of the HTTP URL.</p>"""
    vpc_configuration: NotRequired[
        "capo_iot.types.vpc_destination_configuration.VpcDestinationConfiguration"
    ]
    """<p>Configuration of the virtual private cloud (VPC) connection.</p>"""
    influx_db_configuration: NotRequired[
        "capo_iot.types.influx_db_destination_configuration.InfluxDBDestinationConfiguration"
    ]
    """<p>The configuration of an InfluxDB topic rule destination, which you specify when you call <code>CreateTopicRuleDestination</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TopicRuleDestinationConfiguration) -> dict:
    out: dict = {}
    if "http_url_configuration" in value:
        import capo_iot.types.http_url_destination_configuration

        out["httpUrlConfiguration"] = (
            capo_iot.types.http_url_destination_configuration._serialize_json(
                value["http_url_configuration"]
            )
        )
    if "vpc_configuration" in value:
        import capo_iot.types.vpc_destination_configuration

        out["vpcConfiguration"] = (
            capo_iot.types.vpc_destination_configuration._serialize_json(
                value["vpc_configuration"]
            )
        )
    if "influx_db_configuration" in value:
        import capo_iot.types.influx_db_destination_configuration

        out["influxDBConfiguration"] = (
            capo_iot.types.influx_db_destination_configuration._serialize_json(
                value["influx_db_configuration"]
            )
        )
    return out
