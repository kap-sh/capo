"""Generated from Smithy shape ``com.amazonaws.glue#GetSessionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.session


class GetSessionResponse(TypedDict, closed=True):
    session: NotRequired["capo_glue.types.session.Session"]
    """<p>The session object is returned in the response.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetSessionResponse:
    out: GetSessionResponse = {}  # type: ignore[typeddict-item]
    if data.get("Session") is not None:
        import capo_glue.types.session

        out["session"] = capo_glue.types.session._deserialize_aws_json_1_1(
            data["Session"]
        )
    return out
