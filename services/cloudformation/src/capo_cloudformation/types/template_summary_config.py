"""Generated from Smithy shape ``com.amazonaws.cloudformation#TemplateSummaryConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudformation.types.treat_unrecognized_resource_types_as_warnings


class TemplateSummaryConfig(TypedDict, closed=True):
    treat_unrecognized_resource_types_as_warnings: NotRequired[
        "capo_cloudformation.types.treat_unrecognized_resource_types_as_warnings.TreatUnrecognizedResourceTypesAsWarnings"
    ]
    """<p>If set to <code>True</code>, any unrecognized resource types generate warnings and not an error. Any unrecognized resource types are returned in the <code>Warnings</code> output parameter.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: TemplateSummaryConfig, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "treat_unrecognized_resource_types_as_warnings" in value:
        pairs.append(
            (
                f"{key_prefix}TreatUnrecognizedResourceTypesAsWarnings",
                "true"
                if value["treat_unrecognized_resource_types_as_warnings"]
                else "false",
            )
        )
