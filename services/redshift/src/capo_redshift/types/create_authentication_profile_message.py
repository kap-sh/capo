"""Generated from Smithy shape ``com.amazonaws.redshift#CreateAuthenticationProfileMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift.types.authentication_profile_name_string
    import capo_redshift.types.string


class CreateAuthenticationProfileMessage(TypedDict, closed=True):
    authentication_profile_name: NotRequired[
        "capo_redshift.types.authentication_profile_name_string.AuthenticationProfileNameString"
    ]
    """<p>The name of the authentication profile to be created.</p>"""
    authentication_profile_content: NotRequired["capo_redshift.types.string.String"]
    """<p>The content of the authentication profile in JSON format. The maximum length of the JSON string is determined by a quota for your account.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: CreateAuthenticationProfileMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "authentication_profile_name" in value:
        pairs.append(
            (
                f"{key_prefix}AuthenticationProfileName",
                str(value["authentication_profile_name"]),
            )
        )
    if "authentication_profile_content" in value:
        pairs.append(
            (
                f"{key_prefix}AuthenticationProfileContent",
                str(value["authentication_profile_content"]),
            )
        )
