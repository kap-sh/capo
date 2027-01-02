"""Generated from Smithy shape ``com.amazonaws.iam#AccessAdvisorUsageGranularityType``."""

from typing import Literal, TypeAlias, cast

from capo_iam._protocol.xml import Element

AccessAdvisorUsageGranularityType: TypeAlias = Literal[
    "SERVICE_LEVEL",
    "ACTION_LEVEL",
]


# --- awsQuery ser/de ---
def _to_query_text(value: AccessAdvisorUsageGranularityType) -> str:
    return value


def _from_query_text(text: str) -> AccessAdvisorUsageGranularityType:
    return cast(AccessAdvisorUsageGranularityType, text)


def _serialize_query(
    value: AccessAdvisorUsageGranularityType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> AccessAdvisorUsageGranularityType:
    return _from_query_text(el.text or "")
