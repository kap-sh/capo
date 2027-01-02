"""Generated from Smithy shape ``com.amazonaws.pcaconnectorad#CreateDirectoryRegistrationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pca_connector_ad.types.client_token
    import capo_pca_connector_ad.types.directory_id
    import capo_pca_connector_ad.types.tags


class CreateDirectoryRegistrationRequest(TypedDict, closed=True):
    directory_id: "capo_pca_connector_ad.types.directory_id.DirectoryId"
    """<p> The identifier of the Active Directory.</p>"""
    client_token: NotRequired["capo_pca_connector_ad.types.client_token.ClientToken"]
    """<p>Idempotency token.</p>"""
    tags: NotRequired["capo_pca_connector_ad.types.tags.Tags"]
    """<p>Metadata assigned to a directory registration consisting of a key-value pair.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateDirectoryRegistrationRequest) -> dict:
    out: dict = {}
    out["DirectoryId"] = value["directory_id"]
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    if "tags" in value:
        import capo_pca_connector_ad.types.tags

        out["Tags"] = capo_pca_connector_ad.types.tags._serialize_json(value["tags"])
    return out
