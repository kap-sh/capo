"""Generated from Smithy shape ``com.amazonaws.pcaconnectorad#ListTemplateGroupAccessControlEntriesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pca_connector_ad.types.access_control_entry_list
    import capo_pca_connector_ad.types.next_token


class ListTemplateGroupAccessControlEntriesResponse(TypedDict, closed=True):
    access_control_entries: NotRequired[
        "capo_pca_connector_ad.types.access_control_entry_list.AccessControlEntryList"
    ]
    """<p>An access control entry grants or denies permission to an Active Directory group to enroll certificates for a template.</p>"""
    next_token: NotRequired["capo_pca_connector_ad.types.next_token.NextToken"]
    """<p>Use this parameter when paginating results in a subsequent request after you receive a response with truncated results. Set it to the value of the <code>NextToken</code> parameter from the response you just received.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTemplateGroupAccessControlEntriesResponse:
    out: ListTemplateGroupAccessControlEntriesResponse = {}  # type: ignore[typeddict-item]
    if data.get("AccessControlEntries") is not None:
        import capo_pca_connector_ad.types.access_control_entry_list

        out["access_control_entries"] = (
            capo_pca_connector_ad.types.access_control_entry_list._deserialize_json(
                data["AccessControlEntries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
