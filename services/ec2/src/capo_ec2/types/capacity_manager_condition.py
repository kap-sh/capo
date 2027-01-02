"""Generated from Smithy shape ``com.amazonaws.ec2#CapacityManagerCondition``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.dimension_condition


class CapacityManagerCondition(TypedDict, closed=True):
    dimension_condition: NotRequired[
        "capo_ec2.types.dimension_condition.DimensionCondition"
    ]
    """<p> The dimension-based condition that specifies how to filter the data based on dimension values. </p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: CapacityManagerCondition, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "dimension_condition" in value:
        import capo_ec2.types.dimension_condition

        capo_ec2.types.dimension_condition._serialize_ec2_query(
            value["dimension_condition"], pairs, f"{key_prefix}DimensionCondition"
        )
