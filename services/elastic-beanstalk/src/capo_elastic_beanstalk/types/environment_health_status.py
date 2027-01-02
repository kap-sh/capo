"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#EnvironmentHealthStatus``."""

from typing import Literal, TypeAlias, cast

from capo_elastic_beanstalk._protocol.xml import Element

EnvironmentHealthStatus: TypeAlias = Literal[
    "NoData",
    "Unknown",
    "Pending",
    "Ok",
    "Info",
    "Warning",
    "Degraded",
    "Severe",
    "Suspended",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> EnvironmentHealthStatus:
    return cast(EnvironmentHealthStatus, text)


def _deserialize_query(el: Element) -> EnvironmentHealthStatus:
    return _from_query_text(el.text or "")
