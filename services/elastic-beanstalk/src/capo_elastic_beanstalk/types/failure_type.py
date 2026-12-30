"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#FailureType``."""

from typing import Literal, TypeAlias, cast

from capo_elastic_beanstalk._protocol.xml import Element

FailureType: TypeAlias = Literal[
    "UpdateCancelled",
    "CancellationFailed",
    "RollbackFailed",
    "RollbackSuccessful",
    "InternalFailure",
    "InvalidEnvironmentState",
    "PermissionsError",
]


# --- awsQuery ser/de ---
def from_query_text(text: str) -> FailureType:
    return cast(FailureType, text)


def deserialize_query(el: Element) -> FailureType:
    return from_query_text(el.text or "")
