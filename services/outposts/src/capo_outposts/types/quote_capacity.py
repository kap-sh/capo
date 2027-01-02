"""Generated from Smithy shape ``com.amazonaws.outposts#QuoteCapacity``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.nullable_float
    import capo_outposts.types.quote_capacity_type
    import capo_outposts.types.string


class QuoteCapacity(TypedDict, closed=True):
    quote_capacity_type: NotRequired[
        "capo_outposts.types.quote_capacity_type.QuoteCapacityType"
    ]
    """<p>The type of capacity. Valid values are <code>EC2</code>, <code>EBS</code>, and <code>S3</code>.</p>"""
    unit: NotRequired["capo_outposts.types.string.String"]
    """<p>The unit of measurement for the capacity. For Amazon EC2, this is the instance type (for example, <code>c5.24xlarge</code>). For Amazon EBS and Amazon S3, this is the storage unit (for example, <code>TiB</code> for tebibytes).</p>"""
    quantity: NotRequired["capo_outposts.types.nullable_float.NullableFloat"]
    """<p>The quantity of the specified capacity unit. For Amazon EC2, this is the number of additional instances to add to the Outpost. For Amazon EBS and Amazon S3, this is the total desired end-state capacity of the Outpost.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: QuoteCapacity) -> dict:
    out: dict = {}
    if "quote_capacity_type" in value:
        import capo_outposts.types.quote_capacity_type

        out["QuoteCapacityType"] = (
            capo_outposts.types.quote_capacity_type._serialize_json(
                value["quote_capacity_type"]
            )
        )
    if "unit" in value:
        out["Unit"] = value["unit"]
    if "quantity" in value:
        out["Quantity"] = (
            "NaN"
            if value["quantity"] != value["quantity"]
            else "Infinity"
            if value["quantity"] == float("inf")
            else "-Infinity"
            if value["quantity"] == float("-inf")
            else value["quantity"]
        )
    return out


def _deserialize_json(data: dict) -> QuoteCapacity:
    out: QuoteCapacity = {}  # type: ignore[typeddict-item]
    if data.get("QuoteCapacityType") is not None:
        import capo_outposts.types.quote_capacity_type

        out["quote_capacity_type"] = (
            capo_outposts.types.quote_capacity_type._deserialize_json(
                data["QuoteCapacityType"]
            )
        )
    if data.get("Unit") is not None:
        out["unit"] = data["Unit"]
    if data.get("Quantity") is not None:
        out["quantity"] = float(data["Quantity"])
    return out
