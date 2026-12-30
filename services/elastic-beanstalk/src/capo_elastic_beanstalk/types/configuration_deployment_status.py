"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#ConfigurationDeploymentStatus``."""

from typing import Literal, TypeAlias, cast

from capo_elastic_beanstalk._protocol.xml import Element

ConfigurationDeploymentStatus: TypeAlias = Literal[
    "deployed",
    "pending",
    "failed",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> ConfigurationDeploymentStatus:
    return cast(ConfigurationDeploymentStatus, text)


def deserialize_query(el: Element) -> ConfigurationDeploymentStatus:
    return from_query_text(el.text or "")
