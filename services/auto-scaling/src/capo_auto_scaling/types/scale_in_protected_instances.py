"""Generated from Smithy shape ``com.amazonaws.autoscaling#ScaleInProtectedInstances``."""

from typing import Literal, TypeAlias, cast

from capo_auto_scaling._protocol.xml import Element

ScaleInProtectedInstances: TypeAlias = Literal[
    "Refresh",
    "Ignore",
    "Wait",
]


# --- awsQuery ser/de ---
def _to_query_text(value: ScaleInProtectedInstances) -> str:
    return value


def _from_query_text(text: str) -> ScaleInProtectedInstances:
    return cast(ScaleInProtectedInstances, text)


def _serialize_query(
    value: ScaleInProtectedInstances, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> ScaleInProtectedInstances:
    return _from_query_text(el.text or "")
