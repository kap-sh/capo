"""Generated from Smithy shape ``com.amazonaws.machinelearning#DetailsMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_machine_learning.types.details_attributes
    import capo_machine_learning.types.details_value

DetailsMap: TypeAlias = dict[
    "capo_machine_learning.types.details_attributes.DetailsAttributes",
    "capo_machine_learning.types.details_value.DetailsValue",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DetailsMap:
    out: DetailsMap = {}
    for key, value in data.items():
        import capo_machine_learning.types.details_attributes

        if value is None:
            continue
        out[
            capo_machine_learning.types.details_attributes._deserialize_aws_json_1_1(
                key
            )
        ] = value
    return out
