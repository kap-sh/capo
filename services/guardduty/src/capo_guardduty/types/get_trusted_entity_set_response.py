"""Generated from Smithy shape ``com.amazonaws.guardduty#GetTrustedEntitySetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.expected_bucket_owner
    import capo_guardduty.types.location
    import capo_guardduty.types.name
    import capo_guardduty.types.string
    import capo_guardduty.types.tag_map
    import capo_guardduty.types.timestamp
    import capo_guardduty.types.trusted_entity_set_format
    import capo_guardduty.types.trusted_entity_set_status


class GetTrustedEntitySetResponse(TypedDict, closed=True):
    name: NotRequired["capo_guardduty.types.name.Name"]
    """<p>The name of the threat entity set associated with the specified <code>trustedEntitySetId</code>.</p>"""
    format: NotRequired[
        "capo_guardduty.types.trusted_entity_set_format.TrustedEntitySetFormat"
    ]
    """<p>The format of the file that contains the trusted entity set.</p>"""
    location: NotRequired["capo_guardduty.types.location.Location"]
    """<p>The URI of the file that contains the trusted entity set.</p>"""
    expected_bucket_owner: NotRequired[
        "capo_guardduty.types.expected_bucket_owner.ExpectedBucketOwner"
    ]
    """<p>The Amazon Web Services account ID that owns the Amazon S3 bucket specified in the <b>location</b> parameter.</p>"""
    status: NotRequired[
        "capo_guardduty.types.trusted_entity_set_status.TrustedEntitySetStatus"
    ]
    """<p>The status of the associated trusted entity set.</p>"""
    tags: NotRequired["capo_guardduty.types.tag_map.TagMap"]
    """<p>The tags associated with trusted entity set resource.</p>"""
    created_at: NotRequired["capo_guardduty.types.timestamp.Timestamp"]
    """<p>The timestamp when the associated trusted entity set was created.</p>"""
    updated_at: NotRequired["capo_guardduty.types.timestamp.Timestamp"]
    """<p>The timestamp when the associated trusted entity set was updated.</p>"""
    error_details: NotRequired["capo_guardduty.types.string.String"]
    """<p>The error details when the status is shown as <code>ERROR</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetTrustedEntitySetResponse:
    out: GetTrustedEntitySetResponse = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("format") is not None:
        import capo_guardduty.types.trusted_entity_set_format

        out["format"] = (
            capo_guardduty.types.trusted_entity_set_format._deserialize_json(
                data["format"]
            )
        )
    if data.get("location") is not None:
        out["location"] = data["location"]
    if data.get("expectedBucketOwner") is not None:
        out["expected_bucket_owner"] = data["expectedBucketOwner"]
    if data.get("status") is not None:
        import capo_guardduty.types.trusted_entity_set_status

        out["status"] = (
            capo_guardduty.types.trusted_entity_set_status._deserialize_json(
                data["status"]
            )
        )
    if data.get("tags") is not None:
        import capo_guardduty.types.tag_map

        out["tags"] = capo_guardduty.types.tag_map._deserialize_json(data["tags"])
    if data.get("createdAt") is not None:
        import capo_guardduty.types.timestamp

        out["created_at"] = capo_guardduty.types.timestamp._deserialize_json(
            data["createdAt"]
        )
    if data.get("updatedAt") is not None:
        import capo_guardduty.types.timestamp

        out["updated_at"] = capo_guardduty.types.timestamp._deserialize_json(
            data["updatedAt"]
        )
    if data.get("errorDetails") is not None:
        out["error_details"] = data["errorDetails"]
    return out
