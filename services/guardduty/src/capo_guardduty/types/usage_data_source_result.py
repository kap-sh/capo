"""Generated from Smithy shape ``com.amazonaws.guardduty#UsageDataSourceResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.data_source
    import capo_guardduty.types.total


class UsageDataSourceResult(TypedDict, closed=True):
    data_source: NotRequired["capo_guardduty.types.data_source.DataSource"]
    """<p>The data source type that generated usage.</p>"""
    total: NotRequired["capo_guardduty.types.total.Total"]
    """<p>Represents the total of usage for the specified data source.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UsageDataSourceResult:
    out: UsageDataSourceResult = {}  # type: ignore[typeddict-item]
    if data.get("dataSource") is not None:
        import capo_guardduty.types.data_source

        out["data_source"] = capo_guardduty.types.data_source._deserialize_json(
            data["dataSource"]
        )
    if data.get("total") is not None:
        import capo_guardduty.types.total

        out["total"] = capo_guardduty.types.total._deserialize_json(data["total"])
    return out
