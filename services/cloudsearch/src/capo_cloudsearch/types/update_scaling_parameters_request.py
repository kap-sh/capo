"""Generated from Smithy shape ``com.amazonaws.cloudsearch#UpdateScalingParametersRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudsearch.types.domain_name
    import capo_cloudsearch.types.scaling_parameters


class UpdateScalingParametersRequest(TypedDict, closed=True):
    domain_name: "capo_cloudsearch.types.domain_name.DomainName"
    scaling_parameters: "capo_cloudsearch.types.scaling_parameters.ScalingParameters"


# --- awsQuery ser/de ---
def _serialize_query(
    value: UpdateScalingParametersRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}DomainName", str(value["domain_name"])))
    import capo_cloudsearch.types.scaling_parameters

    capo_cloudsearch.types.scaling_parameters._serialize_query(
        value["scaling_parameters"], pairs, f"{key_prefix}ScalingParameters"
    )
