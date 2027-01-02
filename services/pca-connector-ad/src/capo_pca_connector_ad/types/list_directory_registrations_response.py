"""Generated from Smithy shape ``com.amazonaws.pcaconnectorad#ListDirectoryRegistrationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pca_connector_ad.types.directory_registration_list
    import capo_pca_connector_ad.types.next_token


class ListDirectoryRegistrationsResponse(TypedDict, closed=True):
    directory_registrations: NotRequired[
        "capo_pca_connector_ad.types.directory_registration_list.DirectoryRegistrationList"
    ]
    """<p>Summary information about each directory registration you have created.</p>"""
    next_token: NotRequired["capo_pca_connector_ad.types.next_token.NextToken"]
    """<p>Use this parameter when paginating results in a subsequent request after you receive a response with truncated results. Set it to the value of the <code>NextToken</code> parameter from the response you just received.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListDirectoryRegistrationsResponse:
    out: ListDirectoryRegistrationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("DirectoryRegistrations") is not None:
        import capo_pca_connector_ad.types.directory_registration_list

        out["directory_registrations"] = (
            capo_pca_connector_ad.types.directory_registration_list._deserialize_json(
                data["DirectoryRegistrations"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
