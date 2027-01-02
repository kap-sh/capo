"""Generated from Smithy shape ``com.amazonaws.emr#DescribePersistentAppUIOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.persistent_app_ui


class DescribePersistentAppUIOutput(TypedDict, closed=True):
    persistent_app_ui: NotRequired["capo_emr.types.persistent_app_ui.PersistentAppUI"]
    """<p>The persistent application user interface.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribePersistentAppUIOutput:
    out: DescribePersistentAppUIOutput = {}  # type: ignore[typeddict-item]
    if data.get("PersistentAppUI") is not None:
        import capo_emr.types.persistent_app_ui

        out["persistent_app_ui"] = (
            capo_emr.types.persistent_app_ui._deserialize_aws_json_1_1(
                data["PersistentAppUI"]
            )
        )
    return out
