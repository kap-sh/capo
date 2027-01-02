"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#ApplicationVersionStatus``."""

from typing import Literal, TypeAlias, cast

from capo_elastic_beanstalk._protocol.xml import Element

ApplicationVersionStatus: TypeAlias = Literal[
    "Processed",
    "Unprocessed",
    "Failed",
    "Processing",
    "Building",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> ApplicationVersionStatus:
    return cast(ApplicationVersionStatus, text)


def _deserialize_query(el: Element) -> ApplicationVersionStatus:
    return _from_query_text(el.text or "")
