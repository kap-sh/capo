"""Generated from Smithy shape ``com.amazonaws.ecs#DescribeDaemonRevisionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.daemon_revisions
    import capo_ecs.types.failures


class DescribeDaemonRevisionsResponse(TypedDict, closed=True):
    daemon_revisions: NotRequired["capo_ecs.types.daemon_revisions.DaemonRevisions"]
    """<p>The list of daemon revisions.</p>"""
    failures: NotRequired["capo_ecs.types.failures.Failures"]
    """<p>Any failures associated with the call.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeDaemonRevisionsResponse:
    out: DescribeDaemonRevisionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("daemonRevisions") is not None:
        import capo_ecs.types.daemon_revisions

        out["daemon_revisions"] = (
            capo_ecs.types.daemon_revisions._deserialize_aws_json_1_1(
                data["daemonRevisions"]
            )
        )
    if data.get("failures") is not None:
        import capo_ecs.types.failures

        out["failures"] = capo_ecs.types.failures._deserialize_aws_json_1_1(
            data["failures"]
        )
    return out
