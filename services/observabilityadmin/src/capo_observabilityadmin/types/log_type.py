"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#LogType``."""

from typing import Literal, TypeAlias, cast

"""<p>The following log types are supported for log delivery configuration:</p> <ul> <li> <p>APPLICATION_LOGS – Application-level logs.</p> </li> <li> <p>USAGE_LOGS – Resource usage logs.</p> </li> <li> <p>SECURITY_FINDING_LOGS – Security finding logs.</p> </li> <li> <p>ACCESS_LOGS – Access logs (such as Elastic Load Balancing access logs).</p> </li> <li> <p>CONNECTION_LOGS – Connection logs.</p> </li> <li> <p>S3_SERVER_ACCESS_LOGS – Amazon S3 server access logs.</p> </li> <li> <p>FLOW_LOGS – Amazon Web Services Network Firewall flow logs.</p> </li> <li> <p>ALERT_LOGS – Amazon Web Services Network Firewall alert logs.</p> </li> <li> <p>TLS_LOGS – Amazon Web Services Network Firewall TLS logs.</p> </li> <li> <p>AWS_CONFIG_CONFIGURATION_ITEM_LOGS – Amazon Web Services Config configuration item logs from customer-managed configuration recorders.</p> </li> </ul>"""
LogType: TypeAlias = Literal[
    "APPLICATION_LOGS",
    "USAGE_LOGS",
    "SECURITY_FINDING_LOGS",
    "ACCESS_LOGS",
    "CONNECTION_LOGS",
    "S3_SERVER_ACCESS_LOGS",
    "ALB_ACCESS_LOGS",
    "ALB_CONNECTION_LOGS",
    "ALB_HEALTH_CHECK_LOGS",
    "FLOW_LOGS",
    "ALERT_LOGS",
    "TLS_LOGS",
    "AWS_CONFIG_CONFIGURATION_ITEM_LOGS",
]


# --- restJson1 ser/de ---
def _serialize_json(value: LogType) -> str:
    return value


def _deserialize_json(data: str) -> LogType:
    return cast(LogType, data)
