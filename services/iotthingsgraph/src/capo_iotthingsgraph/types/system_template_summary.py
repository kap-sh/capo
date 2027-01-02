"""Generated from Smithy shape ``com.amazonaws.iotthingsgraph#SystemTemplateSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotthingsgraph.types.arn
    import capo_iotthingsgraph.types.timestamp
    import capo_iotthingsgraph.types.urn
    import capo_iotthingsgraph.types.version


class SystemTemplateSummary(TypedDict, closed=True):
    id: NotRequired["capo_iotthingsgraph.types.urn.Urn"]
    """<p>The ID of the system.</p>"""
    arn: NotRequired["capo_iotthingsgraph.types.arn.Arn"]
    """<p>The ARN of the system.</p>"""
    revision_number: NotRequired["capo_iotthingsgraph.types.version.Version"]
    """<p>The revision number of the system.</p>"""
    created_at: NotRequired["capo_iotthingsgraph.types.timestamp.Timestamp"]
    """<p>The date when the system was created.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SystemTemplateSummary:
    out: SystemTemplateSummary = {}  # type: ignore[typeddict-item]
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
