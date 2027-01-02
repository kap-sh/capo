"""Generated from Smithy shape ``com.amazonaws.inspector2#CodeSecurityScanConfigurationAssociationSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_inspector2.types.code_security_resource


class CodeSecurityScanConfigurationAssociationSummary(TypedDict, closed=True):
    resource: NotRequired[
        "capo_inspector2.types.code_security_resource.CodeSecurityResource"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CodeSecurityScanConfigurationAssociationSummary:
    out: CodeSecurityScanConfigurationAssociationSummary = {}  # type: ignore[typeddict-item]
    if data.get("resource") is not None:
        import capo_inspector2.types.code_security_resource

        out["resource"] = (
            capo_inspector2.types.code_security_resource._deserialize_json(
                data["resource"]
            )
        )
    return out
