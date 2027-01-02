"""Generated from Smithy shape ``com.amazonaws.redshift#DescribeAuthenticationProfilesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.authentication_profile_list


class DescribeAuthenticationProfilesResult(TypedDict, closed=True):
    authentication_profiles: NotRequired[
        "capo_redshift.types.authentication_profile_list.AuthenticationProfileList"
    ]
    """<p>The list of authentication profiles.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DescribeAuthenticationProfilesResult:
    out: DescribeAuthenticationProfilesResult = {}  # type: ignore[typeddict-item]
    child_authentication_profiles = el.find("AuthenticationProfiles")
    if child_authentication_profiles is not None:
        import capo_redshift.types.authentication_profile_list

        out["authentication_profiles"] = (
            capo_redshift.types.authentication_profile_list._deserialize_query(
                child_authentication_profiles
            )
        )
    return out
