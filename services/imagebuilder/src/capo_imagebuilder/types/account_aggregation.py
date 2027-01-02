"""Generated from Smithy shape ``com.amazonaws.imagebuilder#AccountAggregation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.non_empty_string
    import capo_imagebuilder.types.severity_counts


class AccountAggregation(TypedDict, closed=True):
    account_id: NotRequired["capo_imagebuilder.types.non_empty_string.NonEmptyString"]
    """<p>Identifies the account that owns the aggregated resource findings.</p>"""
    severity_counts: NotRequired[
        "capo_imagebuilder.types.severity_counts.SeverityCounts"
    ]
    """<p>Counts by severity level for medium severity and higher level findings, plus a total for all of the findings.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AccountAggregation:
    out: AccountAggregation = {}  # type: ignore[typeddict-item]
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    if data.get("severityCounts") is not None:
        import capo_imagebuilder.types.severity_counts

        out["severity_counts"] = (
            capo_imagebuilder.types.severity_counts._deserialize_json(
                data["severityCounts"]
            )
        )
    return out
