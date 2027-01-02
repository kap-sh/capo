"""Generated from Smithy shape ``com.amazonaws.batch#EvaluateOnExitList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_batch.types.evaluate_on_exit

EvaluateOnExitList: TypeAlias = list["capo_batch.types.evaluate_on_exit.EvaluateOnExit"]


# --- restJson1 ser/de ---
def _serialize_json(value: EvaluateOnExitList) -> list:
    import capo_batch.types.evaluate_on_exit

    out: list = []
    for item in value:
        out.append(capo_batch.types.evaluate_on_exit._serialize_json(item))
    return out


def _deserialize_json(data: list) -> EvaluateOnExitList:
    import capo_batch.types.evaluate_on_exit

    out: EvaluateOnExitList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_batch.types.evaluate_on_exit._deserialize_json(item))
    return out
