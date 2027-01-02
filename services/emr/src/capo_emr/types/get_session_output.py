"""Generated from Smithy shape ``com.amazonaws.emr#GetSessionOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.session


class GetSessionOutput(TypedDict, closed=True):
    session: NotRequired["capo_emr.types.session.Session"]
    """<p>The output displays information about the session.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetSessionOutput:
    out: GetSessionOutput = {}  # type: ignore[typeddict-item]
    if data.get("Session") is not None:
        import capo_emr.types.session

        out["session"] = capo_emr.types.session._deserialize_aws_json_1_1(
            data["Session"]
        )
    return out
