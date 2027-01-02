"""Generated from Smithy shape ``com.amazonaws.s3control#ListAccessGrantsLocationsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3_control._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3_control.types.access_grants_locations_list
    import capo_s3_control.types.continuation_token


class ListAccessGrantsLocationsResult(TypedDict, closed=True):
    next_token: NotRequired[
        "capo_s3_control.types.continuation_token.ContinuationToken"
    ]
    """<p>A pagination token to request the next page of results. Pass this value into a subsequent <code>List Access Grants Locations</code> request in order to retrieve the next page of results.</p>"""
    access_grants_locations_list: NotRequired[
        "capo_s3_control.types.access_grants_locations_list.AccessGrantsLocationsList"
    ]
    """<p>A container for a list of registered locations in an S3 Access Grants instance.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> ListAccessGrantsLocationsResult:
    out: ListAccessGrantsLocationsResult = {}  # type: ignore[typeddict-item]
    child_next_token = el.find("NextToken")
    if child_next_token is not None:
        out["next_token"] = str(child_next_token.text or "")
    child_access_grants_locations_list = el.find("AccessGrantsLocationsList")
    if child_access_grants_locations_list is not None:
        import capo_s3_control.types.access_grants_locations_list

        out["access_grants_locations_list"] = (
            capo_s3_control.types.access_grants_locations_list._deserialize_xml(
                child_access_grants_locations_list
            )
        )
    return out
