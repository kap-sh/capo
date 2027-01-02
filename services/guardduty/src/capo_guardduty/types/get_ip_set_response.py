"""Generated from Smithy shape ``com.amazonaws.guardduty#GetIPSetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.account_id
    import capo_guardduty.types.ip_set_format
    import capo_guardduty.types.ip_set_status
    import capo_guardduty.types.location
    import capo_guardduty.types.name
    import capo_guardduty.types.tag_map


class GetIPSetResponse(TypedDict, closed=True):
    name: NotRequired["capo_guardduty.types.name.Name"]
    """<p>The user-friendly name for the IPSet.</p>"""
    format: NotRequired["capo_guardduty.types.ip_set_format.IpSetFormat"]
    """<p>The format of the file that contains the IPSet.</p>"""
    location: NotRequired["capo_guardduty.types.location.Location"]
    """<p>The URI of the file that contains the IPSet.</p>"""
    status: NotRequired["capo_guardduty.types.ip_set_status.IpSetStatus"]
    """<p>The status of IPSet file that was uploaded.</p>"""
    tags: NotRequired["capo_guardduty.types.tag_map.TagMap"]
    """<p>The tags of the IPSet resource.</p>"""
    expected_bucket_owner: NotRequired["capo_guardduty.types.account_id.AccountId"]
    """<p>The Amazon Web Services account ID that owns the Amazon S3 bucket specified in the <b>location</b> parameter. This field appears in the response only if it was provided during IPSet creation or update.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetIPSetResponse:
    out: GetIPSetResponse = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("format") is not None:
        import capo_guardduty.types.ip_set_format

        out["format"] = capo_guardduty.types.ip_set_format._deserialize_json(
            data["format"]
        )
    if data.get("location") is not None:
        out["location"] = data["location"]
    if data.get("status") is not None:
        import capo_guardduty.types.ip_set_status

        out["status"] = capo_guardduty.types.ip_set_status._deserialize_json(
            data["status"]
        )
    if data.get("tags") is not None:
        import capo_guardduty.types.tag_map

        out["tags"] = capo_guardduty.types.tag_map._deserialize_json(data["tags"])
    if data.get("expectedBucketOwner") is not None:
        out["expected_bucket_owner"] = data["expectedBucketOwner"]
    return out
