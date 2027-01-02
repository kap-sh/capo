"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#ValidationSeverity``."""

from typing import Literal, TypeAlias, cast

from capo_elastic_beanstalk._protocol.xml import Element

ValidationSeverity: TypeAlias = Literal[
    "error",
    "warning",
]


# --- awsQuery ser/de ---
def _from_query_text(text: str) -> ValidationSeverity:
    return cast(ValidationSeverity, text)


def _deserialize_query(el: Element) -> ValidationSeverity:
    return _from_query_text(el.text or "")
