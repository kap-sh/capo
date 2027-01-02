"""Generated from Smithy shape ``com.amazonaws.lightsail#RelationalDatabaseEvent``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.iso_date
    import capo_lightsail.types.resource_name
    import capo_lightsail.types.string
    import capo_lightsail.types.string_list


class RelationalDatabaseEvent(TypedDict, closed=True):
    resource: NotRequired["capo_lightsail.types.resource_name.ResourceName"]
    """<p>The database that the database event relates to.</p>"""
    created_at: NotRequired["capo_lightsail.types.iso_date.IsoDate"]
    """<p>The timestamp when the database event was created.</p>"""
    message: NotRequired["capo_lightsail.types.string.string"]
    """<p>The message of the database event.</p>"""
    event_categories: NotRequired["capo_lightsail.types.string_list.StringList"]
    """<p>The category that the database event belongs to.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RelationalDatabaseEvent:
    out: RelationalDatabaseEvent = {}  # type: ignore[typeddict-item]
    if data.get("resource") is not None:
        out["resource"] = data["resource"]
    if data.get("createdAt") is not None:
        import capo_lightsail.types.iso_date

        out["created_at"] = capo_lightsail.types.iso_date._deserialize_aws_json_1_1(
            data["createdAt"]
        )
    if data.get("message") is not None:
        out["message"] = data["message"]
    if data.get("eventCategories") is not None:
        import capo_lightsail.types.string_list

        out["event_categories"] = (
            capo_lightsail.types.string_list._deserialize_aws_json_1_1(
                data["eventCategories"]
            )
        )
    return out
