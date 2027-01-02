"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsElasticBeanstalkEnvironmentEnvironmentLink``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class AwsElasticBeanstalkEnvironmentEnvironmentLink(TypedDict, closed=True):
    environment_name: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The name of the linked environment.</p>"""
    link_name: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The name of the environment link.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsElasticBeanstalkEnvironmentEnvironmentLink) -> dict:
    out: dict = {}
    if "environment_name" in value:
        out["EnvironmentName"] = value["environment_name"]
    if "link_name" in value:
        out["LinkName"] = value["link_name"]
    return out


def _deserialize_json(data: dict) -> AwsElasticBeanstalkEnvironmentEnvironmentLink:
    out: AwsElasticBeanstalkEnvironmentEnvironmentLink = {}  # type: ignore[typeddict-item]
    if data.get("EnvironmentName") is not None:
        out["environment_name"] = data["EnvironmentName"]
    if data.get("LinkName") is not None:
        out["link_name"] = data["LinkName"]
    return out
