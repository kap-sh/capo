"""Generated from Smithy shape ``com.amazonaws.autoscaling#PredictiveScalingMode``."""

from typing import Literal, TypeAlias, cast

from capo_auto_scaling._protocol.xml import Element

PredictiveScalingMode: TypeAlias = Literal[
    "ForecastAndScale",
    "ForecastOnly",
]


# --- awsQuery ser/de ---
def _to_query_text(value: PredictiveScalingMode) -> str:
    return value


def _from_query_text(text: str) -> PredictiveScalingMode:
    return cast(PredictiveScalingMode, text)


def _serialize_query(
    value: PredictiveScalingMode, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_query_text(value)))


def _deserialize_query(el: Element) -> PredictiveScalingMode:
    return _from_query_text(el.text or "")
