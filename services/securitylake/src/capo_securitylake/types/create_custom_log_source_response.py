"""Generated from Smithy shape ``com.amazonaws.securitylake#CreateCustomLogSourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securitylake.types.custom_log_source_resource


class CreateCustomLogSourceResponse(TypedDict, closed=True):
    source: NotRequired[
        "capo_securitylake.types.custom_log_source_resource.CustomLogSourceResource"
    ]
    """<p>The third-party custom source that was created.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateCustomLogSourceResponse:
    out: CreateCustomLogSourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("source") is not None:
        import capo_securitylake.types.custom_log_source_resource

        out["source"] = (
            capo_securitylake.types.custom_log_source_resource._deserialize_json(
                data["source"]
            )
        )
    return out
