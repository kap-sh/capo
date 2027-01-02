"""Generated from Smithy shape ``com.amazonaws.lightsail#GetDisksResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.disk_list
    import capo_lightsail.types.string


class GetDisksResult(TypedDict, closed=True):
    disks: NotRequired["capo_lightsail.types.disk_list.DiskList"]
    """<p>An array of objects containing information about all block storage disks.</p>"""
    next_page_token: NotRequired["capo_lightsail.types.string.string"]
    """<p>The token to advance to the next page of results from your request.</p> <p>A next page token is not returned if there are no more results to display.</p> <p>To get the next page of results, perform another <code>GetDisks</code> request and specify the next page token using the <code>pageToken</code> parameter.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetDisksResult:
    out: GetDisksResult = {}  # type: ignore[typeddict-item]
    if data.get("disks") is not None:
        import capo_lightsail.types.disk_list

        out["disks"] = capo_lightsail.types.disk_list._deserialize_aws_json_1_1(
            data["disks"]
        )
    if data.get("nextPageToken") is not None:
        out["next_page_token"] = data["nextPageToken"]
    return out
