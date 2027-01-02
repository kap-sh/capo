"""Generated from Smithy shape ``com.amazonaws.mgn#DescribeReplicationConfigurationTemplatesResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.pagination_token
    import capo_mgn.types.replication_configuration_templates


class DescribeReplicationConfigurationTemplatesResponse(TypedDict, closed=True):
    items: NotRequired[
        "capo_mgn.types.replication_configuration_templates.ReplicationConfigurationTemplates"
    ]
    """<p>Request to describe Replication Configuration template by items.</p>"""
    next_token: NotRequired["capo_mgn.types.pagination_token.PaginationToken"]
    """<p>Request to describe Replication Configuration template by next token.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeReplicationConfigurationTemplatesResponse:
    out: DescribeReplicationConfigurationTemplatesResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_mgn.types.replication_configuration_templates

        out["items"] = (
            capo_mgn.types.replication_configuration_templates._deserialize_json(
                data["items"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


def _redact_sensitive(
    value: DescribeReplicationConfigurationTemplatesResponse,
) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "items" in value:
        import capo_mgn.types.replication_configuration_templates

        out["items"] = (
            capo_mgn.types.replication_configuration_templates._redact_sensitive(
                value["items"]
            )
        )
    return out
