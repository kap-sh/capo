"""Generated from Smithy shape ``com.amazonaws.bedrock#ProjectDataRetention``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.data_retention_mode


class ProjectDataRetention(TypedDict, closed=True):
    mode: "capo_bedrock.types.data_retention_mode.DataRetentionMode"
    """<p>The project's data retention mode. Use <code>inherit</code> to defer to the account setting or model default.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ProjectDataRetention) -> dict:
    out: dict = {}
    import capo_bedrock.types.data_retention_mode

    out["mode"] = capo_bedrock.types.data_retention_mode._serialize_json(value["mode"])
    return out


def _deserialize_json(data: dict) -> ProjectDataRetention:
    out: ProjectDataRetention = {}  # type: ignore[typeddict-item]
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
    return out
