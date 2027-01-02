"""Generated from Smithy shape ``com.amazonaws.autoscaling#PredictiveScalingMaxCapacityBreachBehavior``."""

from typing import Literal, TypeAlias, cast

from capo_auto_scaling._protocol.xml import Element

PredictiveScalingMaxCapacityBreachBehavior: TypeAlias = Literal[
    "HonorMaxCapacity",
    "IncreaseMaxCapacity",
]


# --- awsQuery ser/de ---
def _to_query_text(value: PredictiveScalingMaxCapacityBreachBehavior) -> str:
    return value


def _from_query_text(text: str) -> PredictiveScalingMaxCapacityBreachBehavior:
    return cast(PredictiveScalingMaxCapacityBreachBehavior, text)


def _serialize_query(
    value: PredictiveScalingMaxCapacityBreachBehavior,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> PredictiveScalingMaxCapacityBreachBehavior:
    return _from_query_text(el.text or "")
