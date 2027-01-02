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
def _from_query_text(text: str) -> FailureType:
    return cast(FailureType, text)


def _deserialize_query(el: Element) -> FailureType:
    return _from_query_text(el.text or "")
