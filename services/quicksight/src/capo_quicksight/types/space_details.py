"""Generated from Smithy shape ``com.amazonaws.quicksight#SpaceDetails``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_quicksight.types.integer
    import capo_quicksight.types.long
    import capo_quicksight.types.space_description
    import capo_quicksight.types.space_name
    import capo_quicksight.types.space_quick_sight_resources


class SpaceDetails(TypedDict, closed=True):
    name: NotRequired["capo_quicksight.types.space_name.SpaceName"]
    """<p>The display name of the space.</p>"""
    description: NotRequired["capo_quicksight.types.space_description.SpaceDescription"]
    """<p>The description of the space.</p>"""
    resources: NotRequired[
        "capo_quicksight.types.space_quick_sight_resources.SpaceQuickSightResources"
    ]
    """<p>The resources in the space.</p>"""
    created_at: NotRequired["datetime.datetime"]
    """<p>The date and time that the space was created.</p>"""
    updated_at: NotRequired["datetime.datetime"]
    """<p>The date and time that the space was last updated.</p>"""
    consumed_source_size: NotRequired["capo_quicksight.types.long.Long"]
    """<p>The total consumed source size in bytes.</p>"""
    consumed_source_doc_count: NotRequired["capo_quicksight.types.integer.Integer"]
    """<p>The number of consumed source documents.</p>"""
    created_by: NotRequired["str"]
    """<p>The user who created the space.</p>"""
    created_by_arn: NotRequired["str"]
    """<p>The ARN of the user who created the space.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SpaceDetails:
    out: SpaceDetails = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("resources") is not None:
        import capo_quicksight.types.space_quick_sight_resources

        out["resources"] = (
            capo_quicksight.types.space_quick_sight_resources._deserialize_json(
                data["resources"]
            )
        )
    if data.get("createdAt") is not None:
        import capo_quicksight.types._prelude.timestamp

        out["created_at"] = capo_quicksight.types._prelude.timestamp._deserialize_json(
            data["createdAt"]
        )
    if data.get("updatedAt") is not None:
        import capo_quicksight.types._prelude.timestamp

        out["updated_at"] = capo_quicksight.types._prelude.timestamp._deserialize_json(
            data["updatedAt"]
        )
    if data.get("consumedSourceSize") is not None:
        out["consumed_source_size"] = data["consumedSourceSize"]
    if data.get("consumedSourceDocCount") is not None:
        out["consumed_source_doc_count"] = data["consumedSourceDocCount"]
    if data.get("createdBy") is not None:
        out["created_by"] = data["createdBy"]
    if data.get("createdByArn") is not None:
        out["created_by_arn"] = data["createdByArn"]
    return out


def _redact_sensitive(value: SpaceDetails) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    return out
