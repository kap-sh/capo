"""Generated from Smithy shape ``com.amazonaws.athena#ResultReuseConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_athena.types.result_reuse_by_age_configuration


class ResultReuseConfiguration(TypedDict, closed=True):
    result_reuse_by_age_configuration: NotRequired[
        "capo_athena.types.result_reuse_by_age_configuration.ResultReuseByAgeConfiguration"
    ]
    """<p>Specifies whether previous query results are reused, and if so, their maximum age.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ResultReuseConfiguration) -> dict:
    out: dict = {}
    if "result_reuse_by_age_configuration" in value:
        import capo_athena.types.result_reuse_by_age_configuration

        out["ResultReuseByAgeConfiguration"] = (
            capo_athena.types.result_reuse_by_age_configuration._serialize_json(
                value["result_reuse_by_age_configuration"]
            )
        )
    return out


def _deserialize_json(data: dict) -> ResultReuseConfiguration:
    out: ResultReuseConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("ResultReuseByAgeConfiguration") is not None:
        import capo_athena.types.result_reuse_by_age_configuration

        out["result_reuse_by_age_configuration"] = (
            capo_athena.types.result_reuse_by_age_configuration._deserialize_json(
                data["ResultReuseByAgeConfiguration"]
            )
        )
    return out
