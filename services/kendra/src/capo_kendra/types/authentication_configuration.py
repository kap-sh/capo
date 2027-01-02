"""Generated from Smithy shape ``com.amazonaws.kendra#AuthenticationConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kendra.types.basic_authentication_configuration_list


class AuthenticationConfiguration(TypedDict, closed=True):
    basic_authentication: NotRequired[
        "capo_kendra.types.basic_authentication_configuration_list.BasicAuthenticationConfigurationList"
    ]
    """<p>The list of configuration information that's required to connect to and crawl a website host using basic authentication credentials.</p> <p>The list includes the name and port number of the website host.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AuthenticationConfiguration) -> dict:
    out: dict = {}
    if "basic_authentication" in value:
        import capo_kendra.types.basic_authentication_configuration_list

        out["BasicAuthentication"] = (
            capo_kendra.types.basic_authentication_configuration_list._serialize_aws_json_1_1(
                value["basic_authentication"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> AuthenticationConfiguration:
    out: AuthenticationConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("BasicAuthentication") is not None:
        import capo_kendra.types.basic_authentication_configuration_list

        out["basic_authentication"] = (
            capo_kendra.types.basic_authentication_configuration_list._deserialize_aws_json_1_1(
                data["BasicAuthentication"]
            )
        )
    return out
