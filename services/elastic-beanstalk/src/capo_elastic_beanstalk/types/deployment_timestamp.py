"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#DeploymentTimestamp``."""

import datetime
from typing import TypeAlias

from capo_elastic_beanstalk._protocol.xml import Element

DeploymentTimestamp: TypeAlias = datetime.datetime


# --- awsQuery ser/de ---
def from_query_text(text: str) -> DeploymentTimestamp:
    return datetime.datetime.fromisoformat(text.replace("Z", "+00:00"))


def deserialize_query(el: Element) -> DeploymentTimestamp:
    return from_query_text(el.text or "")
