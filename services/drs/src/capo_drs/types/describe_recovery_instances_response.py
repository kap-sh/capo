"""Generated from Smithy shape ``com.amazonaws.drs#DescribeRecoveryInstancesResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_drs.types.describe_recovery_instances_items
    import capo_drs.types.pagination_token


class DescribeRecoveryInstancesResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_drs.types.pagination_token.PaginationToken"]
    """<p>The token of the next Recovery Instance to retrieve.</p>"""
    items: NotRequired[
        "capo_drs.types.describe_recovery_instances_items.DescribeRecoveryInstancesItems"
    ]
    """<p>An array of Recovery Instances.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeRecoveryInstancesResponse:
    out: DescribeRecoveryInstancesResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("items") is not None:
        import capo_drs.types.describe_recovery_instances_items

        out["items"] = (
            capo_drs.types.describe_recovery_instances_items._deserialize_json(
                data["items"]
            )
        )
    return out


def _redact_sensitive(value: DescribeRecoveryInstancesResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "items" in value:
        import capo_drs.types.describe_recovery_instances_items

        out["items"] = (
            capo_drs.types.describe_recovery_instances_items._redact_sensitive(
                value["items"]
            )
        )
    return out
