"""Generated from Smithy shape ``com.amazonaws.iotthingsgraph#FlowTemplateSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotthingsgraph.types.arn
    import capo_iotthingsgraph.types.timestamp
    import capo_iotthingsgraph.types.urn
    import capo_iotthingsgraph.types.version


class FlowTemplateSummary(TypedDict, closed=True):
    id: NotRequired["capo_iotthingsgraph.types.urn.Urn"]
    """<p>The ID of the workflow.</p>"""
    arn: NotRequired["capo_iotthingsgraph.types.arn.Arn"]
    """<p>The ARN of the workflow.</p>"""
    revision_number: NotRequired["capo_iotthingsgraph.types.version.Version"]
    """<p>The revision number of the workflow.</p>"""
    created_at: NotRequired["capo_iotthingsgraph.types.timestamp.Timestamp"]
    """<p>The date when the workflow was created.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> FlowTemplateSummary:
    out: FlowTemplateSummary = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("revisionNumber") is not None:
        out["revision_number"] = data["revisionNumber"]
    if data.get("createdAt") is not None:
        import capo_iotthingsgraph.types.timestamp

        out["created_at"] = (
            capo_iotthingsgraph.types.timestamp._deserialize_aws_json_1_1(
                data["createdAt"]
            )
        )
    return out
