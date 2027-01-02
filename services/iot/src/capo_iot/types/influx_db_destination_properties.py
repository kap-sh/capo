"""Generated from Smithy shape ``com.amazonaws.iot#InfluxDBDestinationProperties``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.influx_db_secret_id
    import capo_iot.types.influx_db_secret_key
    import capo_iot.types.influx_db_secret_type
    import capo_iot.types.influx_db_version
    import capo_iot.types.url


class InfluxDBDestinationProperties(TypedDict, closed=True):
    endpoint: NotRequired["capo_iot.types.url.Url"]
    """<p>The URL of the InfluxDB instance that the destination writes to.</p>"""
    influx_db_version: NotRequired["capo_iot.types.influx_db_version.InfluxDBVersion"]
    """<p>The major version of the InfluxDB instance. Valid values are <code>V2</code> and <code>V3</code>.</p>"""
    secret_id: NotRequired["capo_iot.types.influx_db_secret_id.InfluxDBSecretId"]
    """<p>The ARN or name of the Amazon Web Services Secrets Manager secret that contains the InfluxDB API token.</p>"""
    secret_type: NotRequired["capo_iot.types.influx_db_secret_type.InfluxDBSecretType"]
    """<p>The type of the secret that contains the InfluxDB API token. Valid values are <code>SecretString</code> and <code>SecretBinary</code>.</p>"""
    secret_key: NotRequired["capo_iot.types.influx_db_secret_key.InfluxDBSecretKey"]
    """<p>The key that is read from the secret value when the secret contains a JSON object.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InfluxDBDestinationProperties:
    out: InfluxDBDestinationProperties = {}  # type: ignore[typeddict-item]
    if data.get("endpoint") is not None:
        out["endpoint"] = data["endpoint"]
    if data.get("influxDBVersion") is not None:
        import capo_iot.types.influx_db_version

        out["influx_db_version"] = capo_iot.types.influx_db_version._deserialize_json(
            data["influxDBVersion"]
        )
    if data.get("secretId") is not None:
        out["secret_id"] = data["secretId"]
    if data.get("secretType") is not None:
        import capo_iot.types.influx_db_secret_type

        out["secret_type"] = capo_iot.types.influx_db_secret_type._deserialize_json(
            data["secretType"]
        )
    if data.get("secretKey") is not None:
        out["secret_key"] = data["secretKey"]
    return out
