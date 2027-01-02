"""Generated from Smithy shape ``com.amazonaws.emr#DescribeReleaseLabelOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.os_release_list
    import capo_emr.types.simplified_application_list
    import capo_emr.types.string


class DescribeReleaseLabelOutput(TypedDict, closed=True):
    release_label: NotRequired["capo_emr.types.string.String"]
    """<p>The target release label described in the response.</p>"""
    applications: NotRequired[
        "capo_emr.types.simplified_application_list.SimplifiedApplicationList"
    ]
    """<p>The list of applications available for the target release label. <code>Name</code> is the name of the application. <code>Version</code> is the concise version of the application.</p>"""
    next_token: NotRequired["capo_emr.types.string.String"]
    """<p>The pagination token. Reserved for future use. Currently set to null.</p>"""
    available_os_releases: NotRequired["capo_emr.types.os_release_list.OSReleaseList"]
    """<p>The list of available Amazon Linux release versions for an Amazon EMR release. Contains a Label field that is formatted as shown in <a href="https://docs.aws.amazon.com/AL2/latest/relnotes/relnotes-al2.html"> <i>Amazon Linux 2 Release Notes</i> </a>. For example, <a href="https://docs.aws.amazon.com/AL2/latest/relnotes/relnotes-20220218.html">2.0.20220218.1</a>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeReleaseLabelOutput:
    out: DescribeReleaseLabelOutput = {}  # type: ignore[typeddict-item]
    if data.get("ReleaseLabel") is not None:
        out["release_label"] = data["ReleaseLabel"]
    if data.get("Applications") is not None:
        import capo_emr.types.simplified_application_list

        out["applications"] = (
            capo_emr.types.simplified_application_list._deserialize_aws_json_1_1(
                data["Applications"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("AvailableOSReleases") is not None:
        import capo_emr.types.os_release_list

        out["available_os_releases"] = (
            capo_emr.types.os_release_list._deserialize_aws_json_1_1(
                data["AvailableOSReleases"]
            )
        )
    return out
