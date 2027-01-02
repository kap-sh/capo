"""Generated from Smithy shape ``com.amazonaws.frauddetector#ElementsList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_frauddetector.types.elements

ElementsList: TypeAlias = list["capo_frauddetector.types.elements.Elements"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ElementsList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> ElementsList:
    return [item for item in data if item is not None]


def _redact_sensitive(value: ElementsList) -> list[Any]:
    return ["*** Sensitive Data Redacted ***"] * len(value)
