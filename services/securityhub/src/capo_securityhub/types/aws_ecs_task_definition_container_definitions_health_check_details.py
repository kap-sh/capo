"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsEcsTaskDefinitionContainerDefinitionsHealthCheckDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.integer
    import capo_securityhub.types.non_empty_string_list


class AwsEcsTaskDefinitionContainerDefinitionsHealthCheckDetails(
    TypedDict, closed=True
):
    command: NotRequired[
        "capo_securityhub.types.non_empty_string_list.NonEmptyStringList"
    ]
    """<p>The command that the container runs to determine whether it is healthy.</p>"""
    interval: NotRequired["capo_securityhub.types.integer.Integer"]
    """<p>The time period in seconds between each health check execution. The default value is 30 seconds.</p>"""
    retries: NotRequired["capo_securityhub.types.integer.Integer"]
    """<p>The number of times to retry a failed health check before the container is considered unhealthy. The default value is 3.</p>"""
    start_period: NotRequired["capo_securityhub.types.integer.Integer"]
    """<p>The optional grace period in seconds that allows containers time to bootstrap before failed health checks count towards the maximum number of retries.</p>"""
    timeout: NotRequired["capo_securityhub.types.integer.Integer"]
    """<p>The time period in seconds to wait for a health check to succeed before it is considered a failure. The default value is 5.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(
    value: AwsEcsTaskDefinitionContainerDefinitionsHealthCheckDetails,
) -> dict:
    out: dict = {}
    if "command" in value:
        import capo_securityhub.types.non_empty_string_list

        out["Command"] = capo_securityhub.types.non_empty_string_list._serialize_json(
            value["command"]
        )
    if "interval" in value:
        out["Interval"] = value["interval"]
    if "retries" in value:
        out["Retries"] = value["retries"]
    if "start_period" in value:
        out["StartPeriod"] = value["start_period"]
    if "timeout" in value:
        out["Timeout"] = value["timeout"]
    return out


def _deserialize_json(
    data: dict,
) -> AwsEcsTaskDefinitionContainerDefinitionsHealthCheckDetails:
    out: AwsEcsTaskDefinitionContainerDefinitionsHealthCheckDetails = {}  # type: ignore[typeddict-item]
    if data.get("Command") is not None:
        import capo_securityhub.types.non_empty_string_list

        out["command"] = capo_securityhub.types.non_empty_string_list._deserialize_json(
            data["Command"]
        )
    if data.get("Interval") is not None:
        out["interval"] = data["Interval"]
    if data.get("Retries") is not None:
        out["retries"] = data["Retries"]
    if data.get("StartPeriod") is not None:
        out["start_period"] = data["StartPeriod"]
    if data.get("Timeout") is not None:
        out["timeout"] = data["Timeout"]
    return out
