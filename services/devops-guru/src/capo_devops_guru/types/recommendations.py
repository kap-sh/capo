"""Generated from Smithy shape ``com.amazonaws.devopsguru#Recommendations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_devops_guru.types.recommendation

Recommendations: TypeAlias = list[
    "capo_devops_guru.types.recommendation.Recommendation"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> Recommendations:
    import capo_devops_guru.types.recommendation

    out: Recommendations = []
    for item in data:
        if item is None:
            continue
        out.append(capo_devops_guru.types.recommendation.deserialize_json(item))
    return out
