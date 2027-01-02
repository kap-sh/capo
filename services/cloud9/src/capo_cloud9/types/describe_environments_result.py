"""Generated from Smithy shape ``com.amazonaws.cloud9#DescribeEnvironmentsResult``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloud9.types.environment_list


class DescribeEnvironmentsResult(TypedDict, closed=True):
    environments: NotRequired["capo_cloud9.types.environment_list.EnvironmentList"]
    """<p>Information about the environments that are returned.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeEnvironmentsResult:
    out: DescribeEnvironmentsResult = {}  # type: ignore[typeddict-item]
    if data.get("environments") is not None:
        import capo_cloud9.types.environment_list

        out["environments"] = (
            capo_cloud9.types.environment_list._deserialize_aws_json_1_1(
                data["environments"]
            )
        )
    return out


def _redact_sensitive(value: DescribeEnvironmentsResult) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "environments" in value:
        import capo_cloud9.types.environment_list

        out["environments"] = capo_cloud9.types.environment_list._redact_sensitive(
            value["environments"]
        )
    return out
