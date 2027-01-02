"""Generated from Smithy shape ``com.amazonaws.codebuild#ListReportGroupsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codebuild.types.report_group_arns
    import capo_codebuild.types.string


class ListReportGroupsOutput(TypedDict, closed=True):
    next_token: NotRequired["capo_codebuild.types.string.String"]
    """<p> During a previous call, the maximum number of items that can be returned is the value specified in <code>maxResults</code>. If there more items in the list, then a unique string called a <i>nextToken</i> is returned. To get the next batch of items in the list, call this operation again, adding the next token to the call. To get all of the items in the list, keep calling this operation with each subsequent next token that is returned, until no more next tokens are returned. </p>"""
    report_groups: NotRequired["capo_codebuild.types.report_group_arns.ReportGroupArns"]
    """<p> The list of ARNs for the report groups in the current Amazon Web Services account. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListReportGroupsOutput:
    out: ListReportGroupsOutput = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("reportGroups") is not None:
        import capo_codebuild.types.report_group_arns

        out["report_groups"] = (
            capo_codebuild.types.report_group_arns._deserialize_aws_json_1_1(
                data["reportGroups"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListReportGroupsOutput:
    out: ListReportGroupsOutput = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("reportGroups") is not None:
        import capo_codebuild.types.report_group_arns

        out["report_groups"] = capo_codebuild.types.report_group_arns._deserialize_cbor(
            data["reportGroups"]
        )
    return out
