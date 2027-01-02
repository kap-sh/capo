"""Generated from Smithy shape ``com.amazonaws.ecs#DescribeServiceRevisionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.failures
    import capo_ecs.types.service_revisions


class DescribeServiceRevisionsResponse(TypedDict, closed=True):
    service_revisions: NotRequired["capo_ecs.types.service_revisions.ServiceRevisions"]
    """<p>The list of service revisions described.</p>"""
    failures: NotRequired["capo_ecs.types.failures.Failures"]
    """<p>Any failures associated with the call.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeServiceRevisionsResponse:
    out: DescribeServiceRevisionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("serviceRevisions") is not None:
        import capo_ecs.types.service_revisions

        out["service_revisions"] = (
            capo_ecs.types.service_revisions._deserialize_aws_json_1_1(
                data["serviceRevisions"]
            )
        )
    if data.get("failures") is not None:
        import capo_ecs.types.failures

        out["failures"] = capo_ecs.types.failures._deserialize_aws_json_1_1(
            data["failures"]
        )
    return out
