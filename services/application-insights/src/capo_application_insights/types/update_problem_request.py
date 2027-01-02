"""Generated from Smithy shape ``com.amazonaws.applicationinsights#UpdateProblemRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_application_insights.types.problem_id
    import capo_application_insights.types.update_status
    import capo_application_insights.types.visibility


class UpdateProblemRequest(TypedDict, closed=True):
    problem_id: "capo_application_insights.types.problem_id.ProblemId"
    """<p>The ID of the problem.</p>"""
    update_status: NotRequired[
        "capo_application_insights.types.update_status.UpdateStatus"
    ]
    """<p>The status of the problem. Arguments can be passed for only problems that show a status of <code>RECOVERING</code>.</p>"""
    visibility: NotRequired["capo_application_insights.types.visibility.Visibility"]
    """<p>The visibility of a problem. When you pass a value of <code>IGNORED</code>, the problem is removed from the default view, and all notifications for the problem are suspended. When <code>VISIBLE</code> is passed, the <code>IGNORED</code> action is reversed.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateProblemRequest) -> dict:
    out: dict = {}
    out["ProblemId"] = value["problem_id"]
    if "update_status" in value:
        import capo_application_insights.types.update_status

        out["UpdateStatus"] = (
            capo_application_insights.types.update_status._serialize_aws_json_1_1(
                value["update_status"]
            )
        )
    if "visibility" in value:
        import capo_application_insights.types.visibility

        out["Visibility"] = (
            capo_application_insights.types.visibility._serialize_aws_json_1_1(
                value["visibility"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UpdateProblemRequest) -> dict:
    out: dict = {}
    out["ProblemId"] = value["problem_id"]
    if "update_status" in value:
        import capo_application_insights.types.update_status

        out["UpdateStatus"] = (
            capo_application_insights.types.update_status._serialize_cbor(
                value["update_status"]
            )
        )
    if "visibility" in value:
        import capo_application_insights.types.visibility

        out["Visibility"] = capo_application_insights.types.visibility._serialize_cbor(
            value["visibility"]
        )
    return out
