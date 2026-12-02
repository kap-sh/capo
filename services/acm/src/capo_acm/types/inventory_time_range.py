"""Generated from Smithy shape ``com.amazonaws.acm#InventoryTimeRange``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime


class InventoryTimeRange(TypedDict, closed=True):
    after: NotRequired["datetime.datetime"]
    """The start of the range, included."""
    before: NotRequired["datetime.datetime"]
    """The end of the range, excluded. Must be later than After."""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: InventoryTimeRange) -> dict:
    out: dict = {}
    if "after" in value:
        import capo_acm.types._prelude.timestamp

        out["After"] = capo_acm.types._prelude.timestamp.serialize_aws_json_1_1(
            value["after"]
        )
    if "before" in value:
        import capo_acm.types._prelude.timestamp

        out["Before"] = capo_acm.types._prelude.timestamp.serialize_aws_json_1_1(
            value["before"]
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> InventoryTimeRange:
    out: InventoryTimeRange = {}  # type: ignore[typeddict-item]
    if data.get("After") is not None:
        import capo_acm.types._prelude.timestamp

        out["after"] = capo_acm.types._prelude.timestamp.deserialize_aws_json_1_1(
            data["After"]
        )
    if data.get("Before") is not None:
        import capo_acm.types._prelude.timestamp

        out["before"] = capo_acm.types._prelude.timestamp.deserialize_aws_json_1_1(
            data["Before"]
        )
    return out
