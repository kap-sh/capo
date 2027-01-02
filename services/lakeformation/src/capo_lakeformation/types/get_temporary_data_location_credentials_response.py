"""Generated from Smithy shape ``com.amazonaws.lakeformation#GetTemporaryDataLocationCredentialsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lakeformation.types.credentials_scope
    import capo_lakeformation.types.path_string_list
    import capo_lakeformation.types.temporary_credentials


class GetTemporaryDataLocationCredentialsResponse(TypedDict, closed=True):
    credentials: NotRequired[
        "capo_lakeformation.types.temporary_credentials.TemporaryCredentials"
    ]
    accessible_data_locations: NotRequired[
        "capo_lakeformation.types.path_string_list.PathStringList"
    ]
    """<p>Refers to the Amazon S3 locations that can be accessed through the <code>GetTemporaryCredentialsForLocation</code> API operation.</p>"""
    credentials_scope: NotRequired[
        "capo_lakeformation.types.credentials_scope.CredentialsScope"
    ]
    """<p>The credential scope is determined by the caller's Lake Formation permission on the associated table. Credential scope can be either:</p> <ul> <li> <p>READ - Provides read-only access to the data location.</p> </li> <li> <p>READ_WRITE - Provides both read and write access to the data location.</p> </li> </ul>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetTemporaryDataLocationCredentialsResponse:
    out: GetTemporaryDataLocationCredentialsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Credentials") is not None:
        import capo_lakeformation.types.temporary_credentials

        out["credentials"] = (
            capo_lakeformation.types.temporary_credentials._deserialize_json(
                data["Credentials"]
            )
        )
    if data.get("AccessibleDataLocations") is not None:
        import capo_lakeformation.types.path_string_list

        out["accessible_data_locations"] = (
            capo_lakeformation.types.path_string_list._deserialize_json(
                data["AccessibleDataLocations"]
            )
        )
    if data.get("CredentialsScope") is not None:
        import capo_lakeformation.types.credentials_scope

        out["credentials_scope"] = (
            capo_lakeformation.types.credentials_scope._deserialize_json(
                data["CredentialsScope"]
            )
        )
    return out
