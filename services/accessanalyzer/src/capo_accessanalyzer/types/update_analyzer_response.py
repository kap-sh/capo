"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#UpdateAnalyzerResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_accessanalyzer.types.analyzer_configuration


class UpdateAnalyzerResponse(TypedDict, closed=True):
    configuration: NotRequired[
        "capo_accessanalyzer.types.analyzer_configuration.AnalyzerConfiguration"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateAnalyzerResponse:
    out: UpdateAnalyzerResponse = {}  # type: ignore[typeddict-item]
    if data.get("configuration") is not None:
        import capo_accessanalyzer.types.analyzer_configuration

        out["configuration"] = (
            capo_accessanalyzer.types.analyzer_configuration._deserialize_json(
                data["configuration"]
            )
        )
    return out
