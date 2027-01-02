"""Generated from Smithy shape ``com.amazonaws.securityhub#GroupByResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.group_by_values
    import capo_securityhub.types.non_empty_string


class GroupByResult(TypedDict, closed=True):
    group_by_field: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The attribute by which filtered security findings should be grouped.</p>"""
    group_by_values: NotRequired["capo_securityhub.types.group_by_values.GroupByValues"]
    """<p>An array of grouped values and their respective counts for each <code>GroupByField</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GroupByResult:
    out: GroupByResult = {}  # type: ignore[typeddict-item]
    if data.get("GroupByField") is not None:
        out["group_by_field"] = data["GroupByField"]
    if data.get("GroupByValues") is not None:
        import capo_securityhub.types.group_by_values

        out["group_by_values"] = (
            capo_securityhub.types.group_by_values._deserialize_json(
                data["GroupByValues"]
            )
        )
    return out
