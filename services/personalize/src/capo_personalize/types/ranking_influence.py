"""Generated from Smithy shape ``com.amazonaws.personalize#RankingInfluence``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_personalize.types.ranking_influence_type
    import capo_personalize.types.ranking_influence_weight

RankingInfluence: TypeAlias = dict[
    "capo_personalize.types.ranking_influence_type.RankingInfluenceType",
    "capo_personalize.types.ranking_influence_weight.RankingInfluenceWeight",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(input_to_serialize: RankingInfluence) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_personalize.types.ranking_influence_type

        out[
            capo_personalize.types.ranking_influence_type._serialize_aws_json_1_1(key)
        ] = (
            "NaN"
            if value != value
            else "Infinity"
            if value == float("inf")
            else "-Infinity"
            if value == float("-inf")
            else value
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> RankingInfluence:
    out: RankingInfluence = {}
    for key, value in data.items():
        import capo_personalize.types.ranking_influence_type

        if value is None:
            continue
        out[
            capo_personalize.types.ranking_influence_type._deserialize_aws_json_1_1(key)
        ] = float(value)
    return out
