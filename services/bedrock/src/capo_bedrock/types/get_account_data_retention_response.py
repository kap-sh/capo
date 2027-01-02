"""Generated from Smithy shape ``com.amazonaws.bedrock#GetAccountDataRetentionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.data_retention_mode
    import capo_bedrock.types.timestamp


class GetAccountDataRetentionResponse(TypedDict, closed=True):
    mode: "capo_bedrock.types.data_retention_mode.DataRetentionMode"
    """<p>The data retention mode configured for the account.</p>"""
    updated_at: NotRequired["capo_bedrock.types.timestamp.Timestamp"]
    """<p>The time at which the data retention mode was last updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetAccountDataRetentionResponse:
    out: GetAccountDataRetentionResponse = {}  # type: ignore[typeddict-item]
    if data.get("mode") is not None:
        import capo_bedrock.types.data_retention_mode

        out["mode"] = capo_bedrock.types.data_retention_mode._deserialize_json(
            data["mode"]
        )
    else:
        import typing

        out["mode"] = typing.cast(
            "capo_bedrock.types.data_retention_mode.DataRetentionMode", ""
        )
    if data.get("updatedAt") is not None:
        import capo_bedrock.types.timestamp

        out["updated_at"] = capo_bedrock.types.timestamp._deserialize_json(
            data["updatedAt"]
        )
    return out
