"""Generated from Smithy shape ``com.amazonaws.amplifygen3#AppSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_amplifygen3.types.app_arn
    import capo_amplifygen3.types.app_name
    import capo_amplifygen3.types.app_source_config


class AppSummary(TypedDict, closed=True):
    app_name: "capo_amplifygen3.types.app_name.AppName"
    """<p>The name of the app.</p>"""
    app_arn: "capo_amplifygen3.types.app_arn.AppArn"
    """<p>The Amazon Resource Name (ARN) of the app.</p>"""
    source_config: NotRequired[
        "capo_amplifygen3.types.app_source_config.AppSourceConfig"
    ]
    """<p>The source configuration for the app.</p>"""
    created_at: "datetime.datetime"
    """<p>The time at which the app was created. The value is in ISO-8601 format.</p>"""
    updated_at: NotRequired["datetime.datetime"]
    """<p>The time at which the app was last updated. The value is in ISO-8601 format.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: AppSummary) -> dict:
    out: dict = {}
    out["AppName"] = value["app_name"]
    out["AppArn"] = value["app_arn"]
    if "source_config" in value:
        import capo_amplifygen3.types.app_source_config

        out["SourceConfig"] = capo_amplifygen3.types.app_source_config.serialize_json(
            value["source_config"]
        )
    import capo_amplifygen3.types._prelude.timestamp

    out["CreatedAt"] = capo_amplifygen3.types._prelude.timestamp.serialize_json(
        value["created_at"]
    )
    if "updated_at" in value:
        import capo_amplifygen3.types._prelude.timestamp

        out["UpdatedAt"] = capo_amplifygen3.types._prelude.timestamp.serialize_json(
            value["updated_at"]
        )
    return out


def deserialize_json(data: dict) -> AppSummary:
    out: AppSummary = {}  # type: ignore[typeddict-item]
    if data.get("AppName") is not None:
        out["app_name"] = data["AppName"]
    else:
        out["app_name"] = ""
    if data.get("AppArn") is not None:
        out["app_arn"] = data["AppArn"]
    else:
        out["app_arn"] = ""
    if data.get("SourceConfig") is not None:
        import capo_amplifygen3.types.app_source_config

        out["source_config"] = (
            capo_amplifygen3.types.app_source_config.deserialize_json(
                data["SourceConfig"]
            )
        )
    if data.get("CreatedAt") is not None:
        import capo_amplifygen3.types._prelude.timestamp

        out["created_at"] = capo_amplifygen3.types._prelude.timestamp.deserialize_json(
            data["CreatedAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("UpdatedAt") is not None:
        import capo_amplifygen3.types._prelude.timestamp

        out["updated_at"] = capo_amplifygen3.types._prelude.timestamp.deserialize_json(
            data["UpdatedAt"]
        )
    return out
