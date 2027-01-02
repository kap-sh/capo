"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#EnvironmentStatus``."""

from typing import Literal, TypeAlias, cast

from capo_elastic_beanstalk._protocol.xml import Element

EnvironmentStatus: TypeAlias = Literal[
    "Aborting",
    "Launching",
    "Updating",
    "LinkingFrom",
    "LinkingTo",
    "Ready",
    "Terminating",
    "Terminated",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> EnvironmentStatus:
    return cast(EnvironmentStatus, text)


def _deserialize_query(el: Element) -> EnvironmentStatus:
    return _from_query_text(el.text or "")
