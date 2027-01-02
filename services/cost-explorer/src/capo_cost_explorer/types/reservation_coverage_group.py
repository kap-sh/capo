"""Generated from Smithy shape ``com.amazonaws.costexplorer#ReservationCoverageGroup``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.attributes
    import capo_cost_explorer.types.coverage


class ReservationCoverageGroup(TypedDict, closed=True):
    attributes: NotRequired["capo_cost_explorer.types.attributes.Attributes"]
    """<p>The attributes for this group of reservations.</p>"""
    coverage: NotRequired["capo_cost_explorer.types.coverage.Coverage"]
    """<p>How much instance usage this group of reservations covered.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ReservationCoverageGroup:
    out: ReservationCoverageGroup = {}  # type: ignore[typeddict-item]
    if data.get("Attributes") is not None:
        import capo_cost_explorer.types.attributes

        out["attributes"] = (
            capo_cost_explorer.types.attributes._deserialize_aws_json_1_1(
                data["Attributes"]
            )
        )
    if data.get("Coverage") is not None:
        import capo_cost_explorer.types.coverage

        out["coverage"] = capo_cost_explorer.types.coverage._deserialize_aws_json_1_1(
            data["Coverage"]
        )
    return out
