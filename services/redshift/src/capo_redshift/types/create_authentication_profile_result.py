"""Generated from Smithy shape ``com.amazonaws.redshift#CreateAuthenticationProfileResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.authentication_profile_name_string
    import capo_redshift.types.string


class CreateAuthenticationProfileResult(TypedDict, closed=True):
    authentication_profile_name: NotRequired[
        "capo_redshift.types.authentication_profile_name_string.AuthenticationProfileNameString"
    ]
    """<p>The name of the authentication profile that was created.</p>"""
    authentication_profile_content: NotRequired["capo_redshift.types.string.String"]
    """<p>The content of the authentication profile in JSON format.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> CreateAuthenticationProfileResult:
    out: CreateAuthenticationProfileResult = {}  # type: ignore[typeddict-item]
    child_authentication_profile_name = el.find("AuthenticationProfileName")
    if child_authentication_profile_name is not None:
        out["authentication_profile_name"] = str(
            child_authentication_profile_name.text or ""
        )
    child_authentication_profile_content = el.find("AuthenticationProfileContent")
    if child_authentication_profile_content is not None:
        out["authentication_profile_content"] = str(
            child_authentication_profile_content.text or ""
        )
    return out
