"""Generated from Smithy shape ``com.amazonaws.glue#GetTableVersionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.table_version


class GetTableVersionResponse(TypedDict, closed=True):
    table_version: NotRequired["capo_glue.types.table_version.TableVersion"]
    """<p>The requested table version.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetTableVersionResponse:
    out: GetTableVersionResponse = {}  # type: ignore[typeddict-item]
    if data.get("TableVersion") is not None:
        import capo_glue.types.table_version

        out["table_version"] = capo_glue.types.table_version._deserialize_aws_json_1_1(
            data["TableVersion"]
        )
    return out
