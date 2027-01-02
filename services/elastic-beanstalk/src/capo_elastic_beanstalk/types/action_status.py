"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#ActionStatus``."""

from typing import Literal, TypeAlias, cast

from capo_elastic_beanstalk._protocol.xml import Element

ActionStatus: TypeAlias = Literal[
    "Scheduled",
    "Pending",
    "Running",
    "Unknown",
]


# --- awsQuery ser/de ---
def _to_query_text(value: ActionStatus) -> str:
    return value


def _from_query_text(text: str) -> ActionStatus:
    return cast(ActionStatus, text)


def _serialize_query(
    value: ActionStatus, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> ActionStatus:
    return _from_query_text(el.text or "")
