"""Generated from Smithy shape ``com.amazonaws.lightsail#GetRelationalDatabaseLogStreamsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.string_list


class GetRelationalDatabaseLogStreamsResult(TypedDict, closed=True):
    log_streams: NotRequired["capo_lightsail.types.string_list.StringList"]
    """<p>An object describing the result of your get relational database log streams request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetRelationalDatabaseLogStreamsResult:
    out: GetRelationalDatabaseLogStreamsResult = {}  # type: ignore[typeddict-item]
    if data.get("logStreams") is not None:
        import capo_lightsail.types.string_list

        out["log_streams"] = capo_lightsail.types.string_list._deserialize_aws_json_1_1(
            data["logStreams"]
        )
    return out
