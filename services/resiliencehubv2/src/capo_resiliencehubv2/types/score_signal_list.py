"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#ScoreSignalList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.score_signal

ScoreSignalList: TypeAlias = list["capo_resiliencehubv2.types.score_signal.ScoreSignal"]


# --- restJson1 ser/de ---
def serialize_json(value: ScoreSignalList) -> list:
    import capo_resiliencehubv2.types.score_signal

    out: list = []
    for item in value:
        out.append(capo_resiliencehubv2.types.score_signal.serialize_json(item))
    return out


def deserialize_json(data: list) -> ScoreSignalList:
    import capo_resiliencehubv2.types.score_signal

    out: ScoreSignalList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_resiliencehubv2.types.score_signal.deserialize_json(item))
    return out
